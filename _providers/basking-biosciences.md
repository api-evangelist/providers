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
  href: https://artifacts.apis.io/basking-biosciences/security/basking-biosciences-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/basking-biosciences-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.baskingbiosciences.com/
- group: company
  title: ''
  type: About
  url: https://www.baskingbiosciences.com/about
- group: company
  title: ''
  type: Blog
  url: https://www.baskingbiosciences.com/news
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/basking-biosciences-inc
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.baskingbiosciences.com/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.baskingbiosciences.com/legal/terms-of-use
- group: agent
  href: https://artifacts.apis.io/basking-biosciences/llms/basking-biosciences-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/basking-biosciences-llms.txt
- group: commercial
  href: https://artifacts.apis.io/basking-biosciences/terms/basking-biosciences-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/basking-biosciences-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/basking-biosciences/privacy/basking-biosciences-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/basking-biosciences-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/basking-biosciences/eligibility/basking-biosciences-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/basking-biosciences-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/basking-biosciences/data-license/basking-biosciences-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/basking-biosciences-data-license.yml
coverage:
  checked: '2026-08-10'
  detail: Basking Biosciences is a clinical-stage biopharmaceutical company developing the RNA-aptamer thrombolytic BB-031; its entire web presence is a 20-URL Webflow marketing site (science, programs, publications, news releases, legal) whose sitemap contains no developer, docs, or API path, and api.baskingbiosciences.com does not resolve in DNS.
  evidence:
  - status: 200
    url: https://www.baskingbiosciences.com/sitemap.xml
  - status: 404
    url: https://www.baskingbiosciences.com/openapi.json
  - status: 404
    url: https://www.baskingbiosciences.com/developers
  - status: 404
    url: https://www.baskingbiosciences.com/.well-known/agent-card.json
  - status: 404
    url: https://pypi.org/pypi/basking-biosciences/json
  reason: not-a-software-company
  state: none
created: '2026-07-17'
description: Basking Biosciences is a clinical-stage biopharmaceutical company in Research Triangle, North Carolina (with operations in Mitchelton, Queensland, Australia) developing novel therapies for life-threatening blood clots. Its lead program BB-031 is an investigational RNA aptamer that targets von Willebrand Factor (vWF) to deliver a rapid-onset, targeted, and reversible thrombolytic for acute ischemic stroke, paired with BB-025, a direct-acting reversal agent designed to rapidly neutralize BB-031. The company is running the RAISE Phase 2 clinical trial and is backed by Insight Partners. Surfaced as a VC portfolio company and added to the API Evangelist network; the company publishes no public developer API, SDK, or documentation surface, so this profile carries company identity only.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/basking-biosciences.png
layout: provider
modified: '2026-08-10'
name: Basking Biosciences
nav: Providers
network: true
overview: 'Basking Biosciences is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotech Therapeutics, Biopharmaceutical, Clinical Stage, and Stroke.


  Basking Biosciences'' developer surface includes engineering blog and 11 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 11.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.6
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.6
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
screenshot: https://apis.io/screenshots/basking-biosciences/basking-biosciences-2026-07-25T202426.png
security:
- kind: domain-security
  name: Basking Biosciences Domain Security
  slug: basking-biosciences-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: basking-biosciences
tags:
- Company
- Biotech Therapeutics
- Biopharmaceutical
- Clinical Stage
- Stroke
- Thrombosis
- Drug Development
- Life Sciences
website: https://www.baskingbiosciences.com/
---
