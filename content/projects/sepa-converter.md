+++
title = "Spreadsheet to SEPA XML Converter"
description = "A Node.js workflow converting spreadsheet data into validated SEPA direct debit XML."
weight = 6
category = "Financial operations"
icon = "XML"
stack = ["Node.js", "Excel", "XML", "Validation"]
+++

## Problem
A recurring collection workflow needed to transform spreadsheet rows into structured SEPA Direct Debit XML.

## Approach
I developed a login-protected upload workflow with field validation, schedule checks, duplicate detection, monetary totals and XML generation. Incoming records are mapped to the expected payment structure, and invalid rows are reported with spreadsheet cell references.

## Scope
This summary intentionally omits client identifiers, bank details and operational data. Payment files should be validated with the receiving bank and processed only after authorised review.
