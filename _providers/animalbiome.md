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
    agentic_commerce: platform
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
  score: 19.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL API for AnimalBiome services
  name: AnimalBiome API
  slug: animalbiome-api
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://www.animalbiome.com/blogs/dog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.animalbiome.com/blogs/dog.atom
- group: agent
  href: https://artifacts.apis.io/animalbiome/llms/animalbiome-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/animalbiome-llms.txt
- group: agent
  href: https://artifacts.apis.io/animalbiome/well-known/animalbiome-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/animalbiome-well-known.yml
- group: other
  href: https://artifacts.apis.io/animalbiome/hosts/animalbiome-hosts.yml
  title: ''
  type: Hosts
  url: hosts/animalbiome-hosts.yml
- group: other
  href: https://artifacts.apis.io/animalbiome/vendors/animalbiome-vendors.yml
  title: ''
  type: Vendors
  url: vendors/animalbiome-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.animalbiome.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.animalbiome.com/policies/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.animalbiome.com/pages/press
- group: auth
  href: https://artifacts.apis.io/animalbiome/security/animalbiome-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/animalbiome-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.animalbiome.com/
- group: commercial
  href: https://artifacts.apis.io/animalbiome/terms/animalbiome-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/animalbiome-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/animalbiome/privacy/animalbiome-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/animalbiome-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/animalbiome/eligibility/animalbiome-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/animalbiome-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/animalbiome/data-license/animalbiome-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/animalbiome-data-license.yml
coverage:
  checked: 2026-09-24
  detail: API documentation pages return HTML shells for typical spec URLs, no machine‑readable OpenAPI found.
  evidence:
  - status: 200
    url: https://app.animalbiome.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-09-24'
description: AnimalBiome provides microbiome-based health solutions for pets, offering gut health supplements, microbiome testing kits, and probiotic products. Their platform educates owners on gut health, supports veterinarians, and leverages scientific research to improve animal wellbeing through targeted microbiome interventions.
layout: provider
modified: '2026-10-06'
name: AnimalBiome
nav: Providers
network: true
overview: 'AnimalBiome is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Microbiome, Pet Health, Veterinary Products, Probiotics, and Gut Health.


  AnimalBiome''s developer surface includes engineering blog and 14 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 13.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.92
  coverage:
    artifact_dirs: 14
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 71.4
    operational_transparency: 0.0
  previous_composite: 12.9
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/animalbiome/animalbiome-2026-10-11T094057.png
security:
- kind: domain-security
  name: AnimalBiome Domain Security
  slug: animalbiome-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: animalbiome
tags:
- Microbiome
- Pet Health
- Veterinary Products
- Probiotics
- Gut Health
website: https://www.animalbiome.com/
---
