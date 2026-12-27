---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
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
- group: commercial
  href: https://artifacts.apis.io/incredible-health/plans/incredible-health-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/incredible-health-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.incrediblehealth.com
- group: company
  title: ''
  type: About
  url: https://www.incrediblehealth.com/about/
- group: company
  title: ''
  type: Blog
  url: https://www.incrediblehealth.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.incrediblehealth.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.incrediblehealth.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.incrediblehealth.com/privacy/
- group: operate
  title: ''
  type: Support
  url: https://www.incrediblehealth.com/contact/
- group: start
  title: ''
  type: Login
  url: https://www.incrediblehealth.com/login/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/incrediblehealth
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/incrediblehealth
- group: company
  title: ''
  type: Careers
  url: https://www.incrediblehealth.com/careers/
- group: agent
  href: https://artifacts.apis.io/incredible-health/llms/incredible-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/incredible-health-llms.txt
- group: auth
  href: https://artifacts.apis.io/incredible-health/security/incredible-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/incredible-health-domain-security.yml
- group: other
  href: https://artifacts.apis.io/incredible-health/privacy/incredible-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/incredible-health-privacy-policy.yml
created: '2026-07-17'
description: 'Incredible Health is an AI-native healthcare career marketplace that connects registered nurses, technicians, and technologists with permanent jobs at top hospitals and health systems. It flips traditional recruiting by having employers apply to pre-screened, verified professionals rather than the reverse. The platform serves 1.5 million+ U.S. healthcare workers and 1,500+ employers, including a majority of the nation''s top-ranked hospital systems, cutting time-to-hire from a national average of roughly 86 days to under 20. Two purpose-built AI agents power the marketplace: Gale, a career partner for professionals (resume wizard, interview practice), and Lyn, a voice interview agent for employers that integrates with applicant-tracking systems. Founded by Iman Abuzeid, MD, and headquartered in San Francisco, the company is venture-backed by Andreessen Horowitz, Obvious Ventures, and NFX.'
image: https://www.incrediblehealth.com/wp-content/uploads/2025/11/IncredibleHealth_Meta_Lyn-1.png
layout: provider
modified: '2026-07-19'
name: Incredible Health
nav: Providers
network: true
overview: 'Incredible Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Hiring, Nursing, and Recruiting.


  Incredible Health''s developer surface includes engineering blog, pricing, support, and 12 more developer resources.'
plans:
- name: Incredible Health Plans Pricing
  plan_count: 1
  slug: incredible-health-plans-pricing
random_paper: 36
score:
  band: emerging
  composite: 16.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 12.1
      score: 8.2
      weight: 0.15
    base: 17.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.76
  coverage:
    artifact_dirs: 10
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 16.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/incredible-health/incredible-health-2026-07-25T222244.png
security:
- kind: domain-security
  name: Incredible Health Domain Security
  slug: incredible-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: incredible-health
tags:
- Company
- Healthcare
- Hiring
- Nursing
- Recruiting
- Marketplace
- Artificial Intelligence
- Careers
- Talent
- Workforce
- Talent Marketplace
- Staffing
website: https://www.incrediblehealth.com
---
