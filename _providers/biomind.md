---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
  href: https://artifacts.apis.io/biomind/plans/biomind-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/biomind-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/biomind/hosts/biomind-hosts.yml
  title: ''
  type: Hosts
  url: hosts/biomind-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.biomindhealth.com/terms.html
- group: start
  title: ''
  type: SignUp
  url: https://www.biomindhealth.com/auth/signup.php
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.biomindhealth.com/privacy.html
- group: commercial
  title: ''
  type: Pricing
  url: https://www.biomindhealth.com/pricing.html
- group: auth
  href: https://artifacts.apis.io/biomind/security/biomind-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/biomind-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.biomindhealth.com/
- group: commercial
  href: https://artifacts.apis.io/biomind/terms/biomind-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/biomind-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/biomind/privacy/biomind-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/biomind-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/biomind/eligibility/biomind-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/biomind-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/biomind/ai-preferences/biomind-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/biomind-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/biomind/data-license/biomind-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/biomind-data-license.yml
coverage:
  checked: '2026-09-28'
  detail: The BioMind website provides no developer program or API documentation.
  evidence:
  - status: 200
    url: https://www.biomindhealth.com/
  reason: no-developer-program
  state: none
created: '2026-09-28'
description: BioMind Health is an award‑winning artificial intelligence company delivering a Biological Operating System that merges AI, ancient wisdom, and biotechnology to provide educational health intelligence. The platform offers modules on nutrition, emotion, and biology, serving hospitals, clinicians, and individuals worldwide, aiming to make biological literacy accessible and empower personalized health insights.
layout: provider
modified: '2026-09-28'
name: BioMind
nav: Providers
network: true
overview: 'BioMind is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Health, Biotechnology, and Education.


  BioMind''s developer surface includes signup flow, pricing, and 11 more developer resources.'
plans:
- name: BioMind Plans Pricing
  plan_count: 3
  slug: biomind-plans-pricing
random_paper: 18
score:
  band: emerging
  composite: 18.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 12.1
      score: 6.5
      weight: 0.15
    base: 19.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.94
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 18.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/biomind/biomind-2026-10-11T102322.png
security:
- kind: domain-security
  name: BioMind Domain Security
  slug: biomind-domain-security
  summary_line: TLSv1.3 · DMARC
slug: biomind
tags:
- Company
- Artificial Intelligence
- Health
- Biotechnology
- Education
- Platform
website: https://www.biomindhealth.com/
---
