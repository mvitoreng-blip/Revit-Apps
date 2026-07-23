# -*- coding: utf-8 -*-
"""
PyRevit Script para Revit 2024
Descrição: Copia o valor do parâmetro "Conduit Length" para "Total Conduits Length"
em Conduit Fittings selecionados

Author: mvitoreng-blip
"""

from Autodesk.Revit.DB import Transaction
from Autodesk.Revit.Exceptions import InvalidOperationException

# Obter documento e seleção
doc = __revit__.ActiveUIDocument.Document
uidoc = __revit__.ActiveUIDocument
selection = uidoc.Selection.GetElementIds()

# Verificar se há elementos selecionados
if not selection or selection.Count == 0:
    print("Nenhum elemento selecionado. Por favor, selecione os Conduit Fittings.")
else:
    # Iniciar transação
    transaction = Transaction(doc, "Copiar Conduit Length para Total Conduits Length")
    transaction.Start()
    
    try:
        success_count = 0
        error_count = 0
        
        for element_id in selection:
            element = doc.GetElement(element_id)
            
            try:
                # Tentar obter o parâmetro "Conduit Length"
                param_source = element.LookupParameter("Conduit Length")
                
                if param_source is None:
                    print("Elemento ID {}: Parâmetro 'Conduit Length' não encontrado".format(element.Id))
                    error_count += 1
                    continue
                
                # Obter valor do parâmetro de origem
                value = param_source.AsDouble()
                
                # Tentar obter o parâmetro "Total Conduits Length"
                param_target = element.LookupParameter("Total Conduits Length")
                
                if param_target is None:
                    print("Elemento ID {}: Parâmetro 'Total Conduits Length' não encontrado".format(element.Id))
                    error_count += 1
                    continue
                
                # Verificar se o parâmetro é somente leitura
                if param_target.IsReadOnly:
                    print("Elemento ID {}: Parâmetro 'Total Conduits Length' é somente leitura".format(element.Id))
                    error_count += 1
                    continue
                
                # Atribuir o valor
                param_target.Set(value)
                success_count += 1
                print("Elemento ID {}: Valor {:.2f} atribuído com sucesso".format(element.Id, value))
                
            except InvalidOperationException as e:
                print("Elemento ID {}: Erro - {}".format(element.Id, str(e)))
                error_count += 1
            except Exception as e:
                print("Elemento ID {}: Erro inesperado - {}".format(element.Id, str(e)))
                error_count += 1
        
        # Confirmar transação
        transaction.Commit()
        
        # Exibir resumo
        print("\n" + "="*60)
        print("RESUMO DA OPERAÇÃO")
        print("="*60)
        print("Total de elementos selecionados: {}".format(selection.Count))
        print("Sucessos: {}".format(success_count))
        print("Erros: {}".format(error_count))
        print("="*60)
        
    except Exception as e:
        transaction.Rollback()
        print("Erro ao processar transação: {}".format(str(e)))
