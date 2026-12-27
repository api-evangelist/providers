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
  href: https://artifacts.apis.io/mount/security/mount-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mount-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mount.insure/
- group: company
  title: ''
  type: Blog
  url: https://mount.insure/blogs
- group: other
  title: ''
  type: X
  url: https://x.com/mountinsure
created: '2026-07-17'
description: Mount is a Y Combinator-backed (P26) AI-native insurance carrier built specifically for companies deploying autonomous AI agents in real business processes. Its first product, an AI liability policy marketed as ActiveCover, pairs continuous vulnerability scanning and red-teaming of AI deployments with purpose-built liability coverage across AI-specific risk categories. Mount secures the agent workflow, quantifies the residual operational risk, helps fix vulnerabilities, and transfers the remaining risk through insurance, advertising fast activation and dynamic, usage-based pricing. Founded in 2026 by Fabian Amherd and John Bachmann and based in San Francisco, Mount aims to rebuild the commercial-insurance carrier stack from the ground up with AI at its core. As of this profile Mount publishes a marketing site and blog but no public developer, API, or SDK surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mount.png
layout: provider
modified: '2026-07-20'
name: Mount
nav: Providers
network: true
overview: 'Mount is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Insurtech, Artificial Intelligence, and AI Agents.


  Mount''s developer surface includes engineering blog and 3 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 2.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.21
      facet: regulatory
      mean: 16.6
      score: 1.9
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.62
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 2.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 1.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mount/mount-2026-08-07T184340.png
security:
- kind: domain-security
  name: Mount Domain Security
  slug: mount-domain-security
  summary_line: TLSv1.3 · DMARC
slug: mount
tags:
- Company
- Insurance
- Insurtech
- Artificial Intelligence
- AI Agents
- AI Safety
- Risk Management
- Security
- Y Combinator
website: https://mount.insure/
---
