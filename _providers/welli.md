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
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/welli/hosts/welli-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/welli-hosts.yml
- group: auth
  href: https://artifacts.apis.io/welli/security/welli-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/welli-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.welli.com.co
- group: company
  title: ''
  type: Blog
  url: https://welli.com.co/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.welli.com.co/contacto
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.welli.com.co/politica-de-tratamiento
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.welli.com.co/terminos
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/welli-co
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.welli.com.co/politica-de-tratamiento
coverage:
  checked: '2026-12-24'
  detail: Welli's site (www.welli.com.co, sitemap of 60 pages) is a consumer and clinic lending front end with no developer, API or integration section, its patient app at app.welli.com.co answers 403, and its GitHub org welli-co has no public repositories.
  evidence:
  - status: 200
    url: https://www.welli.com.co
  - status: 200
    url: https://welli.com.co/sitemap-0.xml
  - status: 200
    url: https://www.welli.com.co/clinicas
  - status: 403
    url: https://app.welli.com.co/
  - status: 404
    url: https://www.welli.com.co/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Welli (Welli Colombia S.A.S., Bogotá) is a Colombian healthcare-financing fintech that lends patients money for medical, dental and aesthetic procedures at partner clinics and specialists, with a fully digital application using only a national ID, credit decisions in minutes, repayment in installments, and an application channel over WhatsApp. Clinics offer Welli financing to close treatments and are paid out without carrying collection risk; the company also operates in Peru (welliperu.com). Welli publishes no public developer API.
image: https://welli.com.co/_astro/og-welli.DYpDisu5_dTATx.jpg
layout: provider
modified: '2026-12-24'
name: Welli
nav: Providers
network: true
overview: 'Welli is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Healthcare, Lending, and Patient Financing.


  Welli''s developer surface includes engineering blog, support, and 7 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.08
      facet: regulatory
      mean: 12.1
      score: 11.6
      weight: 0.15
    base: 10.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.17
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Welli Domain Security
  slug: welli-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: welli
tags:
- Company
- Fintech
- Healthcare
- Lending
- Patient Financing
- Colombia
- Consumer Credit
website: https://www.welli.com.co
---
