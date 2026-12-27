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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/deepingsourceinc/llms/deepingsourceinc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/deepingsourceinc-llms.txt
- group: other
  href: https://artifacts.apis.io/deepingsourceinc/hosts/deepingsourceinc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/deepingsourceinc-hosts.yml
- group: other
  href: https://artifacts.apis.io/deepingsourceinc/vendors/deepingsourceinc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/deepingsourceinc-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.deepingsource.io/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.deepingsource.io/legal/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.deepingsource.io/company/news/
- group: other
  title: ''
  type: Leadership
  url: https://www.deepingsource.io/company/team/
- group: company
  title: ''
  type: Blog
  url: https://www.deepingsource.io/resources/blog/
- group: auth
  href: https://artifacts.apis.io/deepingsourceinc/security/deepingsourceinc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/deepingsourceinc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.deepingsource.io
- group: commercial
  href: https://artifacts.apis.io/deepingsourceinc/terms/deepingsourceinc-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/deepingsourceinc-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/deepingsourceinc/privacy/deepingsourceinc-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/deepingsourceinc-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/deepingsourceinc/eligibility/deepingsourceinc-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/deepingsourceinc-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/deepingsourceinc/ai-preferences/deepingsourceinc-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/deepingsourceinc-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/deepingsourceinc/data-license/deepingsourceinc-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/deepingsourceinc-data-license.yml
coverage:
  checked: '2026-10-22'
  detail: The provider's website does not expose any developer documentation or API specifications.
  evidence:
  - status: 200
    url: https://www.deepingsource.io
  reason: no-developer-program
  state: none
created: '2026-10-22'
description: Deepingsourceinc (operating as Deepingsource Inc.) provides anonymized spatial AI solutions that analyze physical space data from cameras and sensors. Their platform helps retailers, stores, and venues understand foot traffic, queue dynamics, and space utilization while preserving privacy. Products include SAAI Care, Insight, Agent, and Suite, targeting retail, drugstores, unmanned stores, and large venues. The company emphasizes privacy‑preserving AI, offering SDKs and developer tools for integration.
image: https://www.deepingsource.io/ds-og-image.jpg
layout: provider
modified: '2026-10-22'
name: Deepingsourceinc
nav: Providers
network: true
overview: 'Deepingsourceinc is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Retail, Spatial Analytics, Privacy, and Anonymization.


  Deepingsourceinc''s developer surface includes engineering blog and 14 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 12.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.82
  coverage:
    artifact_dirs: 14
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
    discoverability: 58.9
    operational_transparency: 0.0
  previous_composite: 11.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/deepingsourceinc/deepingsourceinc-2026-11-03T130429.png
security:
- kind: domain-security
  name: Deepingsourceinc Domain Security
  slug: deepingsourceinc-domain-security
  summary_line: TLSv1.3 · HSTS
slug: deepingsourceinc
tags:
- Artificial Intelligence
- Retail
- Spatial Analytics
- Privacy
- Anonymization
website: https://www.deepingsource.io
---
