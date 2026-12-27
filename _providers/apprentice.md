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
  type: Website
  url: https://www.apprentice.io/
- group: docs
  title: ''
  type: Documentation
  url: https://navigator.apprentice.io/
- group: operate
  title: ''
  type: Support
  url: https://www.apprentice.io/product/support
- group: build
  title: ''
  type: Integrations
  url: https://www.apprentice.io/platform/integrations
- group: commercial
  title: ''
  type: Pricing
  url: https://www.apprentice.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.apprentice.io/learn/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.apprentice.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.apprentice.io/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://app.apprentice.io/
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.apprentice.io/learn/trust-center
- group: auth
  title: ''
  type: Compliance
  url: https://www.apprentice.io/platform/security-compliance
- group: design
  href: https://artifacts.apis.io/apprentice/conformance/apprentice-conformance.yml
  title: ''
  type: Conformance
  url: conformance/apprentice-conformance.yml
- group: auth
  href: https://artifacts.apis.io/apprentice/security/apprentice-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apprentice-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/apprentice/llms/apprentice-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/apprentice-llms.txt
- group: commercial
  href: https://artifacts.apis.io/apprentice/terms/apprentice-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/apprentice-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/apprentice/privacy/apprentice-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/apprentice-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/apprentice/compliance/apprentice-compliance.yml
  title: ''
  type: Attestations
  url: compliance/apprentice-compliance.yml
- group: other
  href: https://artifacts.apis.io/apprentice/eligibility/apprentice-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/apprentice-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/apprentice/ai-preferences/apprentice-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/apprentice-ai-preferences.yml
created: '2026-07-17'
description: Apprentice (apprentice.io) is an AI-native manufacturing platform for the life sciences, delivering Tempo Manufacturing Cloud — a GxP-compliant SaaS suite that unifies a Manufacturing Execution System (MES), Laboratory Execution System (LES), Augmented Work Instructions (AWI), and the Tandem collaboration/guest layer across pharmaceutical, biotech, and cell-and-gene-therapy sites. Tempo digitizes batch records, recipe authoring, and quality data from raw materials to finished goods, and exposes a RESTful Apprentice Public API (7.4+) for integrating Tempo data and metadata with external systems. The platform is SOC 2 Type II and ISO 27001:2022 certified and validated to FDA 21 CFR Part 11. Backed by ICONIQ Capital. This profile was enriched by the API Evangelist pipeline from public surfaces; the Public API reference is gated to customers via their delivery lead / CSM.
image: https://www.apprentice.io/assets/videos/Capabilities-MES-poster-00001.jpg
layout: provider
modified: '2026-07-17'
name: Apprentice
nav: Providers
network: true
overview: 'Apprentice is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Life Sciences, Pharmaceuticals, and Manufacturing.


  Apprentice''s developer surface includes documentation, support, pricing, engineering blog, and 15 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 19.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.42
      facet: regulatory
      mean: 12.1
      score: 9.3
      weight: 0.15
    base: 19.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.04
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 19.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/apprentice/apprentice-2026-07-25T200920.png
security:
- kind: domain-security
  name: Apprentice Domain Security
  slug: apprentice-domain-security
  summary_line: TLSv1.2 · DMARC
- kind: trust-center
  name: Apprentice Trust Center
  slug: apprentice-trust-center
  summary_line: SOC 2 Type II, ISO 27001:2022, 21 CFR Part 11, GxP, GDPR
slug: apprentice
tags:
- Company
- Healthcare
- Life Sciences
- Pharmaceuticals
- Manufacturing
- Manufacturing Execution System
- Cloud
- GxP
- Quality
website: https://www.apprentice.io/
---
