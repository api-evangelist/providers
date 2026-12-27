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
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/motics-technologies/plans/motics-technologies-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/motics-technologies-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.motics.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.motics.ai/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.motics.ai/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.motics.ai/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.motics.ai/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.motics.ai/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://www.motics.ai/blog/
- group: operate
  title: ''
  type: Support
  url: https://intercom.help/motics
- group: auth
  href: https://artifacts.apis.io/motics-technologies/security/motics-technologies-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/motics-technologies-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.motics.ai/security/
- group: agent
  href: https://artifacts.apis.io/motics-technologies/llms/motics-technologies-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/motics-technologies-llms.txt
- group: auth
  href: https://artifacts.apis.io/motics-technologies/security/motics-technologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/motics-technologies-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/motics-technologies/terms/motics-technologies-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/motics-technologies-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/motics-technologies/privacy/motics-technologies-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/motics-technologies-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/motics-technologies/compliance/motics-technologies-compliance.yml
  title: ''
  type: Attestations
  url: compliance/motics-technologies-compliance.yml
- group: other
  href: https://artifacts.apis.io/motics-technologies/eligibility/motics-technologies-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/motics-technologies-eligibility.yml
created: '2026-07-17'
description: Motics Technologies (trading as Motics / Motics Health) is a UK-based healthcare AI automation platform providing AI agents for clinics, hospitals, and care homes. Its five agents — Scribe (clinical notes, letters, discharge summaries), Phone (24/7 AI receptionist and appointment booking), Email (patient communications and inbox triage), Billing (insurance claims and revenue cycle management), and Audit (clinic-wide documentation review for CQC/HCPC readiness) — help clinicians save 2+ hours per day on administrative work. Motics serves NHS trusts, private clinics, care homes, and telehealth providers, integrating with practice management systems including Cliniko, Meddbase, and Nookal, and states NHS Digital, HCPC, GMC, CQC, GDPR, and ISO 27001 compliance. The company is a Techstars portfolio company. No public developer API, SDK, or API reference is published at this time.
image: https://www.motics.ai/images/motics-og.png
layout: provider
modified: '2026-07-20'
name: Motics Technologies
nav: Providers
network: true
overview: 'Motics Technologies is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Artificial Intelligence, AI Agents, and Clinical Documentation.


  Motics Technologies'' developer surface includes pricing, signup flow, engineering blog, support, and 13 more developer resources.'
plans:
- name: Motics Technologies Plans Pricing
  plan_count: 9
  slug: motics-technologies-plans-pricing
random_paper: 24
score:
  band: emerging
  composite: 24.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.06
      facet: regulatory
      mean: 12.1
      score: 12.5
      weight: 0.15
    base: 24.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.88
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 24.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/motics-technologies/motics-technologies-2026-08-07T184320.png
security:
- kind: domain-security
  name: Motics Technologies Domain Security
  slug: motics-technologies-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Motics Technologies Trust Center
  slug: motics-technologies-trust-center
  summary_line: ISO 27001, GDPR
slug: motics-technologies
tags:
- Company
- Healthcare
- Artificial Intelligence
- AI Agents
- Clinical Documentation
- Health Tech
- Medical
- Automation
- United Kingdom
website: https://www.motics.ai/
---
