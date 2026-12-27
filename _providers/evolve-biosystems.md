---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/evolve-biosystems/security/evolve-biosystems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/evolve-biosystems-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.infinanthealth.com/
- group: company
  title: ''
  type: Blog
  url: https://www.infinanthealth.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.infinanthealth.com/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.infinanthealth.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.infinanthealth.com/privacy
- group: company
  title: ''
  type: Newsletter
  url: https://www.infinanthealth.com/newsletter-subscribe
- group: company
  title: ''
  type: Press
  url: https://www.infinanthealth.com/press
- group: company
  title: ''
  type: Investors
  url: https://www.infinanthealth.com/for-investors
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/evolve-biosystems_stock/
- group: agent
  href: https://artifacts.apis.io/evolve-biosystems/llms/evolve-biosystems-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/evolve-biosystems-llms.txt
- group: commercial
  href: https://artifacts.apis.io/evolve-biosystems/plans/evolve-biosystems-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/evolve-biosystems-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/evolve-biosystems/rate-limits/evolve-biosystems-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/evolve-biosystems-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/evolve-biosystems/terms/evolve-biosystems-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/evolve-biosystems-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/evolve-biosystems/eligibility/evolve-biosystems-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/evolve-biosystems-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/evolve-biosystems/ai-preferences/evolve-biosystems-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/evolve-biosystems-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/evolve-biosystems/data-license/evolve-biosystems-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/evolve-biosystems-data-license.yml
coverage:
  checked: '2026-08-12'
  detail: Infinant Health is a UC Davis infant-microbiome biotech that sells the Evivo probiotic and develops the INF108 drug candidate; its only web properties are a HubSpot marketing site and a WordPress consumer store, and api./developer./docs. infinanthealth.com do not resolve in DNS at all.
  evidence:
  - status: 404
    url: https://www.infinanthealth.com/openapi.json
  - status: 404
    url: https://www.infinanthealth.com/.well-known/agent-card.json
  - status: 404
    url: https://www.infinanthealth.com/llms.txt
  - status: 404
    url: https://www.evivo.com/openapi.json
  - status: 404
    url: https://api.github.com/orgs/infinanthealth
  reason: not-a-software-company
  state: none
created: '2026-08-12'
description: 'Infinant Health (formerly Evolve Biosystems) is a privately held life-sciences company in Sacramento, California, spun out of the Foods for Health Institute at the University of California, Davis after more than a decade of research into the infant gut microbiome. Its foundational discovery is B. infantis EVC001, a strain of Bifidobacterium longum subsp. infantis that metabolizes human milk oligosaccharides and has largely disappeared from infants in industrialized countries. The company commercializes that strain as Evivo, a consumer infant probiotic sold direct-to-consumer and through retail, and is developing INF108 as a drug candidate intended to reduce necrotizing enterocolitis in premature infants. Infinant Health is a biotechnology and consumer-health manufacturer rather than a software company: it publishes clinical trials, peer-reviewed publications and investor material, but no developer program, public API, SDK or machine-readable API contract could be found on any
  of its hosts.'
image: https://www.infinanthealth.com/hs-fs/hubfs/Infinant_logo_K_no_mark_new.png?width=500&height=250&name=Infinant_logo_K_no_mark_new.png
layout: provider
modified: '2026-08-12'
name: Infinant Health
nav: Providers
network: true
overview: 'Infinant Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Life Sciences, Health, and Infant Nutrition.


  Infinant Health''s developer surface includes engineering blog, support, and 15 more developer resources.'
plans:
- name: Infinant Health Plans Pricing
  plan_count: 0
  slug: evolve-biosystems-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 0
  name: Infinant Health Rate Limits
  slug: evolve-biosystems-rate-limits
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 11.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.3
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 11.3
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
screenshot: https://apis.io/screenshots/evolve-biosystems/evolve-biosystems-2026-09-02T145439.png
security:
- kind: domain-security
  name: Infinant Health Domain Security
  slug: evolve-biosystems-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: evolve-biosystems
tags:
- Company
- Biotechnology
- Life Sciences
- Health
- Infant Nutrition
- Microbiome
- Probiotics
- Consumer Health
- Pharmaceuticals
- Clinical Research
website: https://www.infinanthealth.com/
---
