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
- group: auth
  href: https://artifacts.apis.io/onehealthcompany/security/onehealthcompany-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onehealthcompany-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fidocure.com/
- group: start
  title: ''
  type: Portal
  url: https://dvm.fidocure.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.fidocure.com/fidocure-blog
- group: operate
  title: ''
  type: Support
  url: https://fidocure.com/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fidocure.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fidocure.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/onehealthcompany/terms/onehealthcompany-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/onehealthcompany-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/onehealthcompany/privacy/onehealthcompany-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/onehealthcompany-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/onehealthcompany/eligibility/onehealthcompany-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/onehealthcompany-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/onehealthcompany/ai-preferences/onehealthcompany-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/onehealthcompany-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/onehealthcompany/data-license/onehealthcompany-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/onehealthcompany-data-license.yml
created: '2026-07-17'
description: The One Health Company is a Palo Alto veterinary precision-oncology company, best known for its FidoCure platform, that brings human-grade precision cancer medicine to dogs. FidoCure sequences a dog's tumor with next-generation DNA sequencing, matches the cancer-driving mutations to targeted therapies, and gives veterinarians an individualized treatment plan grounded in the world's largest proprietary canine cancer dataset (billions of data points across a network of more than 1,300 veterinary clinics). The company was founded in 2015 by Christina Lopes and Ben Lewis on the "One Health" thesis that treating cancer in companion dogs also advances real-world evidence for human oncology. It is backed by Andreessen Horowitz (a16z bio), Y Combinator, Polaris Partners, Borealis Ventures, Lerer Hippeau and Tau Ventures. As of this profile the company exposes a consumer and veterinarian web experience (including a veterinarian login portal) but publishes no public developer API, SDK,
  or programmatic surface.
image: https://fidocure.com/wp-content/uploads/2023/06/FidoCure-Home.png
layout: provider
modified: '2026-07-20'
name: OneHealthCompany
nav: Providers
network: true
overview: 'OneHealthCompany is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Veterinary, Animal Health, Healthcare, and Precision Medicine.


  OneHealthCompany''s developer surface includes developer portal, engineering blog, support, and 9 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 12.1
      score: 6.5
      weight: 0.15
    base: 14.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.62
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 13.6
  provenance: null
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
screenshot: https://apis.io/screenshots/onehealthcompany/onehealthcompany-2026-08-07T190320.png
security:
- kind: domain-security
  name: OneHealthCompany Domain Security
  slug: onehealthcompany-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: onehealthcompany
tags:
- Company
- Veterinary
- Animal Health
- Healthcare
- Precision Medicine
- Oncology
- Genomics
- Artificial Intelligence
- Real-World Evidence
website: https://fidocure.com/
---
