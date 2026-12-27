---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  href: https://artifacts.apis.io/vibe-bio/security/vibe-bio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vibe-bio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vibebio.com/
- group: company
  title: ''
  type: Blog
  url: https://vibebio.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://vibebio.com/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vibebio.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vibebio.com/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/vibe-bio/terms/vibe-bio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vibe-bio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vibe-bio/privacy/vibe-bio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vibe-bio-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/vibe-bio/eligibility/vibe-bio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vibe-bio-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/vibe-bio/ai-preferences/vibe-bio-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/vibe-bio-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/vibe-bio/data-license/vibe-bio-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/vibe-bio-data-license.yml
created: '2026-07-17'
description: Vibe Bio is a biopharma AI company whose VibeOne platform provides AI decision infrastructure for business development and licensing teams, accelerating therapeutic asset diligence by turning unstructured scientific and clinical data into decision-ready outputs across a source, prioritize, evaluate, and decide workflow. The company also operates a venture fund backing founders developing cures for rare and overlooked diseases. VibeOne is offered as a demo-request enterprise SaaS product; no public API or developer platform is published at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vibe-bio.png
layout: provider
modified: '2026-07-21'
name: Vibe Bio
nav: Providers
network: true
overview: 'Vibe Bio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biopharma, Artificial Intelligence, Drug Discovery, and Business Development.


  Vibe Bio''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.81
      facet: regulatory
      mean: 12.1
      score: 6.7
      weight: 0.15
    base: 13.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.51
  coverage:
    artifact_dirs: 10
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
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 12.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vibe-bio/vibe-bio-2026-09-02T165840.png
security:
- kind: domain-security
  name: Vibe Bio Domain Security
  slug: vibe-bio-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: vibe-bio
tags:
- Company
- Biopharma
- Artificial Intelligence
- Drug Discovery
- Business Development
- Life Sciences
- Rare Disease
- Venture Fund
website: https://vibebio.com/
---
