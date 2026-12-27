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
  score: 1.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/targetrwe/security/targetrwe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/targetrwe-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.pedestalhealth.com
- group: agent
  href: https://artifacts.apis.io/targetrwe/llms/targetrwe-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/targetrwe-llms.txt
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pedestalhealth.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pedestalhealth.com/engage-terms-of-use/
- group: company
  title: ''
  type: Blog
  url: https://www.pedestalhealth.com/resources/news/
- group: operate
  title: ''
  type: Support
  url: https://www.pedestalhealth.com/contact/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pedestalhealth/
created: '2026-07-17'
description: Pedestal Health, formerly Target RWE (and NoviSci), is a Durham, North Carolina real-world evidence and health-data company serving life sciences organizations and health systems. It generates regulatory-grade real-world evidence from large-scale observational data and longitudinal patient cohorts across hepatology, dermatology, and gastroenterology (including the TARGET-NASH, TARGET-Derm, and TARGET-Gastro registries), supporting clinical development, regulatory strategy, and care delivery. The company operates as a data, research, and services provider and does not publish a public developer API, SDK, or documentation surface. This profile was surfaced as a portfolio company of Norwest Venture Partners and enriched from the company's public website (targetrwe.com now redirects to pedestalhealth.com).
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/targetrwe.png
layout: provider
modified: '2026-07-21'
name: Pedestal Health (formerly Target RWE)
nav: Providers
network: true
overview: 'Pedestal Health (formerly Target RWE) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Life Sciences, Real-World Evidence, and Health Data.


  Pedestal Health (formerly Target RWE)''s developer surface includes engineering blog, support, and 6 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 10.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.7
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 9.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/targetrwe/targetrwe-2026-09-02T162542.png
security:
- kind: domain-security
  name: Pedestal Health (formerly Target RWE) Domain Security
  slug: targetrwe-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: targetrwe
tags:
- Company
- Healthcare
- Life Sciences
- Real-World Evidence
- Health Data
- Clinical Research
- Analytics
- Pharmaceuticals
website: https://www.pedestalhealth.com
---
