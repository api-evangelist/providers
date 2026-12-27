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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/cloverpop/llms/cloverpop-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cloverpop-llms.txt
- group: auth
  href: https://artifacts.apis.io/cloverpop/well-known/cloverpop-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cloverpop-app-security.txt
- group: agent
  href: https://artifacts.apis.io/cloverpop/well-known/cloverpop-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cloverpop-well-known.yml
- group: other
  href: https://artifacts.apis.io/cloverpop/hosts/cloverpop-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cloverpop-hosts.yml
- group: other
  href: https://artifacts.apis.io/cloverpop/vendors/cloverpop-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cloverpop-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cloverpop.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cloverpop.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.cloverpop.com/press
- group: company
  title: ''
  type: Blog
  url: https://www.cloverpop.com/blog
- group: auth
  href: https://artifacts.apis.io/cloverpop/security/cloverpop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cloverpop-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cloverpop.com
- group: commercial
  href: https://artifacts.apis.io/cloverpop/terms/cloverpop-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cloverpop-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cloverpop/privacy/cloverpop-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cloverpop-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cloverpop/eligibility/cloverpop-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cloverpop-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cloverpop/ai-preferences/cloverpop-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cloverpop-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cloverpop/data-license/cloverpop-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cloverpop-data-license.yml
coverage:
  checked: '2026-10-09'
  detail: No OpenAPI or other machine-readable contract found at known API hosts.
  evidence:
  - status: 0
    url: https://api.cloverpop.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-10-09'
description: Cloverpop provides an Enterprise Decision Intelligence Platform that combines AI, human expertise, and business processes to accelerate and improve decision-making across organizations. Their solutions include Decision Intelligence Platform, CloverPlan Forecasting, D‑Sight™, and Decision‑Back™ Transformation, helping enterprises achieve faster decisions, higher ROI, and resilient operations.
image: https://www.cloverpop.com/hubfs/value.webp
layout: provider
modified: '2026-10-09'
name: Cloverpop
nav: Providers
network: true
overview: 'Cloverpop is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Decision Intelligence, AI Assistant, Business Analytics, Supply Chain, and Sales & Marketing.


  Cloverpop''s developer surface includes engineering blog and 15 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.69
      facet: regulatory
      mean: 12.1
      score: 16.7
      weight: 0.15
    base: 13.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.48
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 9.5
  previous_composite: 14.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cloverpop/cloverpop-2026-11-03T124611.png
security:
- kind: domain-security
  name: Cloverpop Domain Security
  slug: cloverpop-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cloverpop
tags:
- Decision Intelligence
- AI Assistant
- Business Analytics
- Supply Chain
- Sales & Marketing
- Pharma R&D
- Innovation
website: https://www.cloverpop.com
---
