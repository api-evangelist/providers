---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 45.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for creating, quoting, and sending printed letters.
  name: Print and Mail API
  slug: print-and-mail-api
- baseURL: https://printandmailcompany.com/api/v1
  baseurl_source: declared
  description: 'Print and mail letters worldwide (printed and posted in Germany, France, Belgium or Luxembourg). Upload a PDF or compose a letter, create a draft with the exact price, then send it (paid from prepaid '
  name: Print and Mail Company API API
  slug: print-and-mail-company-api-api
artifact_total: 10
common:
- group: design
  href: https://artifacts.apis.io/printandmailcompany-com/rules/printandmailcompany-com-rules.yml
  title: ''
  type: Spectral
  url: rules/printandmailcompany-com-rules.yml
- group: design
  href: https://artifacts.apis.io/printandmailcompany-com/json-ld/printandmailcompany-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/printandmailcompany-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/printandmailcompany-com/vocabulary/printandmailcompany-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/printandmailcompany-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/printandmailcompany-com/data-model/printandmailcompany-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/printandmailcompany-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/printandmailcompany-com/security/printandmailcompany-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/printandmailcompany-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/printandmailcompany-com/errors/printandmailcompany-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/printandmailcompany-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/printandmailcompany-com/conformance/printandmailcompany-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/printandmailcompany-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/printandmailcompany-com/llms/printandmailcompany-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/printandmailcompany-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/printandmailcompany-com/mcp/printandmailcompany-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/printandmailcompany-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/printandmailcompany-com/well-known/printandmailcompany-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/printandmailcompany-com-security.txt
- group: agent
  href: https://artifacts.apis.io/printandmailcompany-com/well-known/printandmailcompany-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/printandmailcompany-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/printandmailcompany-com/hosts/printandmailcompany-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/printandmailcompany-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/printandmailcompany-com/vendors/printandmailcompany-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/printandmailcompany-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/printandmailcompany-com/security/printandmailcompany-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/printandmailcompany-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/printandmailcompany-com/security/printandmailcompany-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/printandmailcompany-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://printandmailcompany.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://printandmailcompany.com/en
- group: docs
  title: ''
  type: Documentation
  url: https://printandmailcompany.com/en
- group: docs
  title: ''
  type: APIReference
  url: https://printandmailcompany.com/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://printandmailcompany.com/en/sign-up
- group: commercial
  title: ''
  type: Pricing
  url: https://printandmailcompany.com/en/pricing
- group: start
  title: ''
  type: SignUp
  url: https://printandmailcompany.com/en/sign-up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://printandmailcompany.com/en/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://printandmailcompany.com/en/legal/privacy
created: '2026-11-21'
description: Print and Mail Company provides an online service to print, address, and mail physical letters and documents worldwide. Users can upload PDFs, generate envelopes, and send invoices, reminders, or marketing mail via a RESTful API. The platform supports AI‑assistant integration, offers pricing per page, and includes features like tracking, international destinations, and compliance with postal regulations.
image: https://printandmailcompany.com/en/opengraph-image
json_schemas:
- name: Address
  property_count: 8
  slug: printandmailcompany-com-address
- name: Document
  property_count: 16
  slug: printandmailcompany-com-document
- name: Letter
  property_count: 22
  slug: printandmailcompany-com-letter
jsonld:
- class_count: 4
  name: Printandmailcompany Com Context
  property_count: 45
  slug: printandmailcompany-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at printandmailcompany.com.
  name: Print and Mail Company MCP Server
  slug: printandmailcompany-com-mcp-yml
modified: '2026-11-21'
name: Print and Mail Company
nav: Providers
network: true
overview: 'Print and Mail Company publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API API, and 1 more. Tagged areas include Company, Print, Mail, and International.


  The Print and Mail Company catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Print and Mail Company''s developer surface includes documentation, API reference, getting-started guide, pricing, signup flow, and 19 more developer resources.'
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Print and Mail Company API Rules
  rule_count: 48
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 1
  slug: printandmailcompany-com-rules
score:
  band: developing
  composite: 43.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.16
  coverage:
    artifact_dirs: 17
    catalog_earned: 54.8
    catalog_earned_first_party: 0.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 35.6
    contract_quality: 53.9
    developer_ergonomics: 37.2
    discoverability: 76.7
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - global
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.2
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Print and Mail Company Domain Security
  slug: printandmailcompany-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Print and Mail Company Vulnerability Disclosure
  slug: printandmailcompany-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: printandmailcompany-com
tags:
- Company
- Print
- Mail
- International
website: https://printandmailcompany.com/
---
