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
  href: https://artifacts.apis.io/ataraxis/security/ataraxis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ataraxis-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ataraxis.ai
- group: start
  title: ''
  type: Login
  url: https://portal.ataraxis.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ataraxis.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ataraxis.ai/terms-conditions
- group: company
  title: ''
  type: Blog
  url: https://www.ataraxis.ai/news-resources
- group: operate
  title: ''
  type: Support
  url: https://www.ataraxis.ai/contact-us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ataraxis-ai
- group: agent
  href: https://artifacts.apis.io/ataraxis/llms/ataraxis-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ataraxis-llms.txt
- group: commercial
  href: https://artifacts.apis.io/ataraxis/terms/ataraxis-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ataraxis-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ataraxis/privacy/ataraxis-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ataraxis-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ataraxis/eligibility/ataraxis-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ataraxis-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ataraxis/ai-preferences/ataraxis-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ataraxis-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ataraxis/data-license/ataraxis-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ataraxis-data-license.yml
created: '2026-07-17'
description: Ataraxis AI is a precision-medicine company building clinical AI foundation models that make disease predictable, beginning with oncology. Founded in 2022 by Jan Witowski, MD, PhD, and Krzysztof Geras, PhD (both formerly of NYU), Ataraxis trains multi-modal AI on hundreds of millions of pathology images to assess disease aggressiveness and predict cancer recurrence, treatment response, and survival. Its first product, Ataraxis Breast, is an AI-native, clinically validated prognostic and predictive test suite for breast cancer (Recurrence Risk, Chemotherapy Benefit, and Neoadjuvant Response) delivering same-day results without exhausting physical tissue. The company is backed by Obvious Ventures, AIX Ventures, and Giant Ventures, and advised by Turing Award winner Yann LeCun. Ataraxis operates a clinician portal rather than a public developer API; this profile captures its public identity, legal, and security surface for the API Evangelist network.
image: https://cdn.prod.website-files.com/66f22558f0bee9421463707b/66f22558f0bee94214637099_ataraxis-logo-black.svg
layout: provider
modified: '2026-07-18'
name: Ataraxis
nav: Providers
network: true
overview: 'Ataraxis is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Artificial Intelligence, Precision Medicine, and Oncology.


  Ataraxis'' developer surface includes engineering blog, support, and 12 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 15.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 12.1
      score: 8.2
      weight: 0.15
    base: 16.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.5
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 15.5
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
screenshot: https://apis.io/screenshots/ataraxis/ataraxis-2026-07-25T201519.png
security:
- kind: domain-security
  name: Ataraxis Domain Security
  slug: ataraxis-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ataraxis
tags:
- Company
- Healthcare
- Artificial Intelligence
- Precision Medicine
- Oncology
- Cancer Diagnostics
- Machine Learning
- Digital Pathology
website: https://ataraxis.ai
---
