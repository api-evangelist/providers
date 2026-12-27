---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/rescript/vendors/rescript-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/rescript-vendors.yml
- group: auth
  href: https://artifacts.apis.io/rescript/well-known/rescript-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/rescript-help-security.txt
- group: agent
  href: https://artifacts.apis.io/rescript/well-known/rescript-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rescript-well-known.yml
- group: other
  href: https://artifacts.apis.io/rescript/hosts/rescript-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rescript-hosts.yml
- group: docs
  title: ''
  type: Documentation
  url: https://help.rescript.ai/
- group: auth
  href: https://artifacts.apis.io/rescript/security/rescript-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rescript-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rescript.ai/
- group: start
  title: ''
  type: Login
  url: https://rescript.ai/login
- group: operate
  title: ''
  type: Support
  url: https://help.rescript.ai/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.google.com/document/d/e/2PACX-1vRrKCc5qbaai1OhoSi2SPdyxr5cRZXL64ZY-apgs6HdTrfe7mjRcjKHxhJbnCuPoyvUh2O4idpw_Zce/pub
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.google.com/document/d/e/2PACX-1vS1vXmeBCLbeoR1wEXHc8bvmuJlOegMSDcZvJ5opIHOcI7eOZ7Ugk4qdtFw2252eg/pub
- group: company
  title: ''
  type: Careers
  url: https://rescript.ai/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rescript-ai
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://docs.google.com/document/d/e/2PACX-1vRrKCc5qbaai1OhoSi2SPdyxr5cRZXL64ZY-apgs6HdTrfe7mjRcjKHxhJbnCuPoyvUh2O4idpw_Zce/pub
coverage:
  checked: '2026-12-23'
  detail: rescript.ai sells a demo-gated legal and policy AI web app; its site, Intercom help center (help.rescript.ai) and app host carry no API, SDK, OpenAPI, MCP or developer documentation, and its Rescript-AI GitHub org has no public repositories.
  evidence:
  - status: 200
    url: https://rescript.ai/
  - status: 200
    url: https://help.rescript.ai/en/
  - status: 404
    url: https://rescript.ai/llms.txt
  - status: 404
    url: https://rescript.ai/pricing
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Rescript (rescript.ai) is a Washington, DC company founded in 2023 that builds AI systems for legal and public policy work. Its platform lets law firms, public affairs teams, lobbyists and compliance managers research statutes and regulations, monitor legislation, proposed rules, public comments and hearings across federal, state and local jurisdictions, transcribe and summarize hearings, and produce 50-state surveys and memos. Rescript is backed by Y Combinator and does not publish a public API, SDK or developer program.
image: https://rescript.ai/static/landing/og-image.png
layout: provider
modified: '2026-12-23'
name: Rescript
nav: Providers
network: true
overview: 'Rescript is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Legal Tech, Public Policy, and Regulatory Compliance.


  Rescript''s developer surface includes documentation, support, and 12 more developer resources.'
plans:
- name: Rescript Plans Pricing
  plan_count: 0
  slug: rescript-plans-pricing
random_paper: 36
score:
  band: emerging
  composite: 16.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.65
      facet: regulatory
      mean: 13.3
      score: 17.6
      weight: 0.15
    base: 15.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.11
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 58.9
    operational_transparency: 9.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Rescript Domain Security
  slug: rescript-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rescript
tags:
- Company
- Artificial Intelligence
- Legal Tech
- Public Policy
- Regulatory Compliance
- Government Affairs
website: https://rescript.ai/
---
