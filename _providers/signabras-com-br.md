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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 7.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/signabras-com-br/security/signabras-com-br-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/signabras-com-br-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/signabras-com-br/llms/signabras-com-br-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/signabras-com-br-llms.txt
- group: agent
  href: https://artifacts.apis.io/signabras-com-br/mcp/signabras-com-br-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/signabras-com-br-mcp.yml
- group: auth
  href: https://artifacts.apis.io/signabras-com-br/well-known/signabras-com-br-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/signabras-com-br-security.txt
- group: agent
  href: https://artifacts.apis.io/signabras-com-br/well-known/signabras-com-br-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/signabras-com-br-well-known.yml
- group: other
  href: https://artifacts.apis.io/signabras-com-br/hosts/signabras-com-br-hosts.yml
  title: ''
  type: Hosts
  url: hosts/signabras-com-br-hosts.yml
- group: other
  href: https://artifacts.apis.io/signabras-com-br/vendors/signabras-com-br-vendors.yml
  title: ''
  type: Vendors
  url: vendors/signabras-com-br-vendors.yml
- group: auth
  href: https://artifacts.apis.io/signabras-com-br/security/signabras-com-br-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/signabras-com-br-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/signabras-com-br/security/signabras-com-br-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/signabras-com-br-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://signabras.com.br/
- group: docs
  title: ''
  type: Documentation
  url: https://signabras.com.br/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://signabras.com.br/termos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://signabras.com.br/privacidade
- group: operate
  title: ''
  type: Support
  url: https://signabras.com.br/contato
coverage:
  checked: '2026-11-24'
  detail: No public API documentation or machine‑readable contract was found; attempts to fetch https://signabras.com.br/api returned 404.
  evidence:
  - status: 404
    url: https://signabras.com.br/api
  reason: no-developer-program
  state: none
created: '2026-11-24'
description: SignaBras is a Brazilian digital certificate provider offering e-CPF and e-CNPJ solutions compliant with ICP-Brasil standards. It enables individuals and businesses to obtain electronic certificates online through video verification, supporting secure electronic signatures, tax filings, invoicing, and access to government portals. The service includes various plans for MEI, companies, accountants, and healthcare professionals, with payment options via Pix or card, and provides renewal, support, and compliance documentation.
image: https://signabras.com.br/images/og-default.png
layout: provider
mcp_servers:
- description: Remote MCP server at signabras.com.br.
  name: SignaBras MCP Server
  slug: signabras-com-br-mcp-yml
modified: '2026-11-24'
name: SignaBras
nav: Providers
network: true
overview: 'SignaBras is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Digital Certificates, Brazil, e-CPF, e-CNPJ, and Online Verification.


  SignaBras'' developer surface includes documentation, support, and 12 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 15.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.19
      facet: regulatory
      mean: 15.1
      score: 23.0
      weight: 0.15
    base: 14.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.45
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 68.3
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SignaBras Domain Security
  slug: signabras-com-br-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: SignaBras Vulnerability Disclosure
  slug: signabras-com-br-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: signabras-com-br
tags:
- Digital Certificates
- Brazil
- e-CPF
- e-CNPJ
- Online Verification
website: https://signabras.com.br/
---
