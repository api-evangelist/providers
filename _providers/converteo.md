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
artifact_total: 2
common:
- group: auth
  title: ''
  type: Compliance
  url: https://northamerica.converteo.com/
- group: agent
  href: https://artifacts.apis.io/converteo/llms/converteo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/converteo-llms.txt
- group: other
  href: https://artifacts.apis.io/converteo/hosts/converteo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/converteo-hosts.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Converteo
- group: auth
  href: https://artifacts.apis.io/converteo/security/converteo-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/converteo-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/converteo/security/converteo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/converteo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://converteo.com/
- group: company
  title: ''
  type: Blog
  url: https://converteo.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://converteo.com/pricing-et-excellence-commerciale/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://converteo.com/analytics-cro/privacy-compliance/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://converteo.com/mentions-legales/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/converteo/
coverage:
  checked: '2026-11-24'
  detail: Converteo is a Data & AI marketing consultancy; converteo.com has no docs, llms.txt or API host, and api.converteo.com does not resolve.
  evidence:
  - status: 200
    url: https://converteo.com/
  - status: 404
    url: https://converteo.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-11-24'
description: Converteo is a Paris-founded Data & AI consulting partner for marketing and customer experience growth, working on brand discoverability, buying experience, analytics and CRO, privacy compliance and AI-driven marketing and operations. It is a services firm and publishes no public developer API, documentation or machine-readable contract.
image: https://northamerica.converteo.com/assets/converteo-x-mark.png
layout: provider
modified: '2026-11-24'
name: Converteo
nav: Providers
network: true
overview: 'Converteo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consulting, Data, Artificial Intelligence, and Marketing.


  Converteo''s developer surface includes engineering blog, pricing, and 10 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.03
      facet: regulatory
      mean: 15.1
      score: 15.3
      weight: 0.15
    base: 14.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.31
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Converteo Domain Security
  slug: converteo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Converteo Trust Center
  slug: converteo-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
slug: converteo
tags:
- Company
- Consulting
- Data
- Artificial Intelligence
- Marketing
- Customer Experience
- Analytics
website: https://converteo.com/
---
