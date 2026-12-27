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
  href: https://artifacts.apis.io/brain/security/brain-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brain-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://brain.co
- group: company
  title: ''
  type: Blog
  url: https://brain.co/news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://brain.co/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://brain.co/terms
- group: operate
  title: ''
  type: Support
  url: https://brain.co/contact
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.brain.co
- group: other
  href: https://artifacts.apis.io/brain/privacy/brain-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/brain-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/brain/compliance/brain-compliance.yml
  title: ''
  type: Attestations
  url: compliance/brain-compliance.yml
created: '2026-07-17'
description: Brain Co. builds agent-native operating systems for institutions across the public and private sectors. Its Atlas platform powers GovOS — permitting, licensing, claims, and casework for government agencies at national scale — and InsuranceOS for underwriting, claims, authorization, and insurance operations, with an emphasis on sovereign-grade security and vendor neutrality. Founded in 2025 and based in San Francisco, the company was cofounded by Elad Gil, Jared Kushner, and Luis Videgaray, with a team drawn from Google, DeepMind, NVIDIA, Palantir, and Tesla. Brain Co. does not currently publish a public API, developer portal, SDKs, or OpenAPI definitions; this profile tracks its public web surface (news, trust center, privacy and terms) pending any future developer program.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/brain.png
layout: provider
modified: '2026-07-18'
name: Brain
nav: Providers
network: true
overview: 'Brain is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Government, and Insurance.


  Brain''s developer surface includes engineering blog, support, and 7 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 16.6
      score: 8.1
      weight: 0.15
    base: 11.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.05
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 10.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/brain/brain-2026-07-25T203701.png
security:
- kind: domain-security
  name: Brain Domain Security
  slug: brain-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: brain
tags:
- Company
- Artificial Intelligence
- AI Agents
- Government
- Insurance
- Enterprise Software
- Automation
- Healthcare
website: https://brain.co
---
