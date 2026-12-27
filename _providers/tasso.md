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
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://www.tassoinc.com/press
- group: company
  title: ''
  type: Website
  url: https://tassoinc.com/
- group: other
  title: ''
  type: Solutions
  url: https://tassoinc.com/solutions
- group: operate
  title: ''
  type: Support
  url: https://tassoinc.com/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tassoinc.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tassoinc.com/privacy-policy
- group: company
  title: ''
  type: Press
  url: https://tassoinc.com/press
- group: auth
  href: https://artifacts.apis.io/tasso/security/tasso-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tasso-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://tassoinc.com/security-vulnerability-disclosure
- group: auth
  href: https://artifacts.apis.io/tasso/security/tasso-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tasso-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/tasso/llms/tasso-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tasso-llms.txt
- group: commercial
  href: https://artifacts.apis.io/tasso/terms/tasso-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tasso-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tasso/privacy/tasso-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tasso-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tasso/eligibility/tasso-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tasso-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/tasso/ai-preferences/tasso-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tasso-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/tasso/data-license/tasso-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tasso-data-license.yml
created: '2026-07-17'
description: Tasso, Inc. designs painless, needle-free blood collection devices and an end-to-end logistics platform for decentralized and at-home blood sampling. Its product line includes Tasso+ for capillary whole-blood collection, the Tasso-M20/Mini for dried blood microsampling, and the tile-T20 for liquid serum and plasma, enabling remote specimen collection for clinical trials, patient screening, diagnostics, and research. Tasso pairs the hardware with kitting, shipping, and sample-return logistics and is cited in over 100 peer-reviewed publications. It was surfaced as a Techstars portfolio company and added to the API Evangelist network. No public developer API surface was found at the time of enrichment.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tasso.png
layout: provider
modified: '2026-10-06'
name: Tasso
nav: Providers
network: true
overview: 'Tasso is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Blood Collection, Microsampling, Diagnostics, and Clinical Trials.


  Tasso''s developer surface includes engineering blog, support, and 14 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 15.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.83
      facet: regulatory
      mean: 12.1
      score: 17.6
      weight: 0.15
    base: 14.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.55
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 9.5
  previous_composite: 15.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tasso/tasso-2026-09-02T162559.png
security:
- kind: domain-security
  name: Tasso Domain Security
  slug: tasso-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Tasso Vulnerability Disclosure
  slug: tasso-vulnerability-disclosure
  summary_line: contact published
slug: tasso
tags:
- Company
- Blood Collection
- Microsampling
- Diagnostics
- Clinical Trials
- Decentralized Trials
- Medical Devices
- Healthcare
- Life Sciences
- Logistics
website: https://tassoinc.com/
---
