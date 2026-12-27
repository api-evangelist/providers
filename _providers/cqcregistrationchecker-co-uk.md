---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: CQC Registration Checker Agentic Access
  operation_count: 8
  slug: cqcregistrationchecker-co-uk-agentic-access
  summary_line: 8 operations · 7 acting
api_count: 1
apis:
- baseURL: https://cqcregistrationchecker.co.uk
  baseurl_source: declared
  description: Enquiry tools from the site's published OpenAPI 3.1 (served at /openapi.json and advertised in /.well-known/api-catalog) - enquiry_describe, enquiry_fields and submit_enquiry, exposed as POST /mcp/too
  name: CQC Registration Checker Enquiry API
  slug: cqcregistrationchecker-co-uk-enquiry-api
- baseURL: https://cqcregistrationchecker.co.uk
  baseurl_source: declared
  description: CQC registration checker tools from the site's published OpenAPI 3.1 - checker_start, checker_answer and checker_tree walk the questionnaire on whether a care or health service in England must registe
  name: CQC Registration Checker Guide API
  slug: cqcregistrationchecker-co-uk-guide-api
- baseURL: https://cqcregistrationchecker.co.uk
  baseurl_source: declared
  conformant_ops: 0
  description: The site's own MCP server (Model Context Protocol, Streamable HTTP) at https://cqcregistrationchecker.co.uk/mcp, described in its published OpenAPI as POST /mcp (JSON-RPC) and GET /mcp (server card).
  name: CQC Registration Checker MCP API
  slug: cqcregistrationchecker-co-uk-mcp-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/cqcregistrationchecker-co-uk/capabilities/cqcregistrationchecker-co-uk-capability-edges.yml
  title: CQC Registration Checker Business Capability Map
  type: CapabilityMap
  url: capabilities/cqcregistrationchecker-co-uk-capability-edges.yml
- group: auth
  title: ''
  type: Security
  url: https://cqcregistrationchecker.co.uk/terms
- group: operate
  href: https://artifacts.apis.io/cqcregistrationchecker-co-uk/lifecycle/cqcregistrationchecker-co-uk-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/cqcregistrationchecker-co-uk-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cqcregistrationchecker-co-uk/lifecycle/cqcregistrationchecker-co-uk-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cqcregistrationchecker-co-uk-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/cqcregistrationchecker-co-uk/overlays/cqcregistrationchecker-co-uk-enquiry-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cqcregistrationchecker-co-uk-enquiry-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/cqcregistrationchecker-co-uk/agentic-access/cqcregistrationchecker-co-uk-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cqcregistrationchecker-co-uk-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/cqcregistrationchecker-co-uk/rules/cqcregistrationchecker-co-uk-rules.yml
  title: ''
  type: Spectral
  url: rules/cqcregistrationchecker-co-uk-rules.yml
- group: design
  href: https://artifacts.apis.io/cqcregistrationchecker-co-uk/vocabulary/cqcregistrationchecker-co-uk-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cqcregistrationchecker-co-uk-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cqcregistrationchecker-co-uk/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cqcregistrationchecker-co-uk/conventions/cqcregistrationchecker-co-uk-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cqcregistrationchecker-co-uk-conventions.yml
- group: design
  href: https://artifacts.apis.io/cqcregistrationchecker-co-uk/errors/cqcregistrationchecker-co-uk-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cqcregistrationchecker-co-uk-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cqcregistrationchecker-co-uk/conformance/cqcregistrationchecker-co-uk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cqcregistrationchecker-co-uk-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cqcregistrationchecker-co-uk/llms/cqcregistrationchecker-co-uk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cqcregistrationchecker-co-uk-llms.txt
- group: build
  href: https://artifacts.apis.io/cqcregistrationchecker-co-uk/mcp/cqcregistrationchecker-co-uk-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/cqcregistrationchecker-co-uk-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/cqcregistrationchecker-co-uk/mcp/cqcregistrationchecker-co-uk-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cqcregistrationchecker-co-uk-mcp.yml
- group: auth
  href: https://artifacts.apis.io/cqcregistrationchecker-co-uk/well-known/cqcregistrationchecker-co-uk-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cqcregistrationchecker-co-uk-security.txt
- group: agent
  href: https://artifacts.apis.io/cqcregistrationchecker-co-uk/well-known/cqcregistrationchecker-co-uk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cqcregistrationchecker-co-uk-well-known.yml
- group: other
  href: https://artifacts.apis.io/cqcregistrationchecker-co-uk/hosts/cqcregistrationchecker-co-uk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cqcregistrationchecker-co-uk-hosts.yml
- group: other
  href: https://artifacts.apis.io/cqcregistrationchecker-co-uk/vendors/cqcregistrationchecker-co-uk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cqcregistrationchecker-co-uk-vendors.yml
- group: auth
  href: https://artifacts.apis.io/cqcregistrationchecker-co-uk/authentication/cqcregistrationchecker-co-uk-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cqcregistrationchecker-co-uk-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cqcregistrationchecker-co-uk/security/cqcregistrationchecker-co-uk-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cqcregistrationchecker-co-uk-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cqcregistrationchecker-co-uk/security/cqcregistrationchecker-co-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cqcregistrationchecker-co-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cqcregistrationchecker.co.uk/
- group: company
  title: ''
  type: About
  url: https://cqcregistrationchecker.co.uk/about/
- group: operate
  title: ''
  type: Support
  url: https://cqcregistrationchecker.co.uk/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cqcregistrationchecker.co.uk/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cqcregistrationchecker.co.uk/privacy/
- group: commercial
  href: https://artifacts.apis.io/cqcregistrationchecker-co-uk/terms/cqcregistrationchecker-co-uk-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cqcregistrationchecker-co-uk-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cqcregistrationchecker-co-uk/privacy/cqcregistrationchecker-co-uk-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cqcregistrationchecker-co-uk-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cqcregistrationchecker-co-uk/eligibility/cqcregistrationchecker-co-uk-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cqcregistrationchecker-co-uk-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cqcregistrationchecker-co-uk/ai-preferences/cqcregistrationchecker-co-uk-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cqcregistrationchecker-co-uk-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cqcregistrationchecker-co-uk/data-license/cqcregistrationchecker-co-uk-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cqcregistrationchecker-co-uk-data-license.yml
created: '2026-11-04'
description: CQC Registration Checker (cqcregistrationchecker.co.uk) is a free UK web tool that helps care and health services in England work out whether they must register with the Care Quality Commission, using a short questionnaire grounded in Schedule 1 of the 2014 Regulated Activities Regulations. The site also publishes guides on the 14 regulated activities, CQC registration cost and the new-provider registration process, plus citable datasets on the CQC fees scheme, registration requirements and ratings and enforcement, each sourced to CQC and legislation.gov.uk pages.
image: https://cqcregistrationchecker.co.uk/og.png
layout: provider
mcp_servers:
- description: The site's own Model Context Protocol server, served from cqcregistrationchecker.co.uk over Streamable HTTP (JSON-RPC 2.0, stateless, JSON responses). Exposes the CQC registration checker decision gui
  name: CQC Registration Checker MCP Server
  slug: cqc-registration-checker-mcp-server
modified: '2026-11-09'
name: CQC Registration Checker
nav: Providers
network: true
overview: 'CQC Registration Checker publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Enquiry API, Guide API, and MCP API. Tagged areas include Company, Healthcare, Care Quality Commission, Regulatory Compliance, and Social Care.


  The CQC Registration Checker catalog on APIs.io includes 1 Spectral governance ruleset.


  CQC Registration Checker''s developer surface includes authentication, support, and 30 more developer resources.'
plans:
- name: CQC Registration Checker Plans Pricing
  plan_count: 0
  slug: cqcregistrationchecker-co-uk-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 0
  name: CQC Registration Checker Rate Limits
  slug: cqcregistrationchecker-co-uk-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: CQC Registration Checker API Rules
  rule_count: 47
  severity_counts:
    error: 41
    hint: 0
    info: 5
    warn: 1
  slug: cqcregistrationchecker-co-uk-rules
security:
- kind: authentication
  name: CQC Registration Checker Authentication
  slug: cqcregistrationchecker-co-uk-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: CQC Registration Checker Domain Security
  slug: cqcregistrationchecker-co-uk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: CQC Registration Checker Vulnerability Disclosure
  slug: cqcregistrationchecker-co-uk-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: check-cqc-registration
  slug: cqcregistrationchecker-co-uk-check-cqc-registration
  url: https://artifacts.apis.io/cqcregistrationchecker-co-uk/skills/cqcregistrationchecker-co-uk-check-cqc-registration.md
- name: submit-enquiry
  slug: cqcregistrationchecker-co-uk-submit-enquiry
  url: https://artifacts.apis.io/cqcregistrationchecker-co-uk/skills/cqcregistrationchecker-co-uk-submit-enquiry.md
slug: cqcregistrationchecker-co-uk
tags:
- Company
- Healthcare
- Care Quality Commission
- Regulatory Compliance
- Social Care
- United Kingdom
- Datasets
website: https://cqcregistrationchecker.co.uk/
---
