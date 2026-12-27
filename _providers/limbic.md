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
  href: https://artifacts.apis.io/limbic/security/limbic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/limbic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://limbic.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.limbic.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://www.limbic.ai/contact-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.limbic.ai/faq
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/limbicai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.limbic.ai/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.limbic.ai/limbic-website-privacy-notice
- group: auth
  href: https://artifacts.apis.io/limbic/conformance/limbic-conformance.yml
  title: ''
  type: Compliance
  url: conformance/limbic-conformance.yml
- group: design
  href: https://artifacts.apis.io/limbic/conformance/limbic-conformance.yml
  title: ''
  type: Conformance
  url: conformance/limbic-conformance.yml
- group: agent
  href: https://artifacts.apis.io/limbic/llms/limbic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/limbic-llms.txt
- group: commercial
  href: https://artifacts.apis.io/limbic/terms/limbic-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/limbic-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/limbic/privacy/limbic-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/limbic-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/limbic/eligibility/limbic-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/limbic-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/limbic/ai-preferences/limbic-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/limbic-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/limbic/data-license/limbic-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/limbic-data-license.yml
created: '2026-07-17'
description: Limbic is a clinical AI company for mental healthcare, founded in 2020 and headquartered in New York with a London engineering base. Its two products — Limbic Access, a Class IIa (UKCA) medical device for conversational patient intake, assessment and clinical decision support, and Limbic Care, an AI companion delivering guided CBT and on-demand support between therapy sessions — are embedded by health plans, health systems, behavioral health providers and NHS Talking Therapies services. Both are built on the proprietary "Limbic Layer", a clinical reasoning layer that sits between the user and a large language model to enforce validated clinical guidance. Limbic Access embeds into a provider website with a small script snippet rather than a public developer API; the company publishes no developer portal, OpenAPI definitions or SDKs, and integrates with EHR and patient management systems through customer engagements. Research code accompanying its peer-reviewed studies (including
  work published in Nature Medicine) is open on GitHub.
image: https://uploads-ssl.webflow.com/667422dda15ffb3c3198a488/66b3d5d21755c0be946d1d54_og_image_main.webp
layout: provider
modified: '2026-07-19'
name: Limbic
nav: Providers
network: true
overview: 'Limbic is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Mental Health, Artificial Intelligence, and Clinical Decision Support.


  Limbic''s developer surface includes engineering blog, support, and 14 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 17.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.35
      facet: regulatory
      mean: 12.1
      score: 14.4
      weight: 0.15
    base: 17.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.75
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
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
  previous_composite: 17.8
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Health
    regime_id: health
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/limbic/limbic-2026-07-25T225158.png
security:
- kind: domain-security
  name: Limbic Domain Security
  slug: limbic-domain-security
  summary_line: TLSv1.3 · DMARC
slug: limbic
tags:
- Company
- Healthcare
- Mental Health
- Artificial Intelligence
- Clinical Decision Support
- Digital Health
- Medical Devices
- Behavioral Health
- NHS
website: https://limbic.ai/
---
