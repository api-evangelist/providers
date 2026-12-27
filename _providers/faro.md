---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://farohealth.com'', ''status'': 308, ''note'': ''declared website redirects to https://faro.ai/ — a different registrable domain (farohealth.com -> faro.ai), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
- group: company
  title: ''
  type: Website
  url: https://farohealth.com
- group: company
  title: ''
  type: Blog
  url: https://farohealth.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://farohealth.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://farohealth.com/terms-of-use
- group: auth
  title: ''
  type: TrustCenter
  url: https://farohealth.com/trust-center
- group: auth
  title: ''
  type: Compliance
  url: https://farohealth.com/trust-center
- group: auth
  title: ''
  type: Security
  url: https://farohealth.com/trust-center
- group: auth
  href: https://artifacts.apis.io/faro/security/faro-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/faro-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/faro/security/faro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/faro-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/faro/terms/faro-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/faro-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/faro/privacy/faro-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/faro-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/faro/compliance/faro-compliance.yml
  title: ''
  type: Attestations
  url: compliance/faro-compliance.yml
- group: other
  href: https://artifacts.apis.io/faro/eligibility/faro-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/faro-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/faro/ai-preferences/faro-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/faro-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/faro/data-license/faro-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/faro-data-license.yml
created: '2026-07-17'
description: Faro Health is an AI platform for clinical development that helps biopharma and clinical research teams design and execute better studies. Founded in 2019 and headquartered in San Diego, California, Faro provides study design optimization, automated protocol document authoring, and clinical workflow automation, digitizing and structuring trial protocols so teams can accelerate development without compromising scientific rigor, patient safety, or patient-centricity. Faro is backed by investors including General Catalyst.
image: https://cdn.sanity.io/images/yxsfedk7/production/185c5deae8cf9acd46e7b5bf68b8ff3ebe97f109-1200x630.png?w=1200&h=630&fit=max&auto=format
layout: provider
modified: '2026-07-19'
name: Faro
nav: Providers
network: true
overview: 'Faro is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Clinical Development, Clinical Trials, Healthcare, and Life Sciences.


  Faro''s developer surface includes engineering blog and 14 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 17.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.08
      facet: regulatory
      mean: 12.1
      score: 19.3
      weight: 0.15
    base: 16.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.38
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 17.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/faro/faro-2026-07-25T214234.png
security:
- kind: domain-security
  name: Faro Domain Security
  slug: faro-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Faro Vulnerability Disclosure
  slug: faro-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Faro Trust Center
  slug: faro-trust-center
  summary_line: SOC 2 Type II, ISO 27001:2022, ISO 9001:2015
slug: faro
tags:
- Company
- Clinical Development
- Clinical Trials
- Healthcare
- Life Sciences
- Artificial Intelligence
- Biopharma
- Protocol Authoring
- Workflow Automation
website: https://farohealth.com
---
