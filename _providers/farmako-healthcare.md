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
- group: other
  href: https://artifacts.apis.io/farmako-healthcare/hosts/farmako-healthcare-hosts.yml
  title: ''
  type: Hosts
  url: hosts/farmako-healthcare-hosts.yml
- group: other
  href: https://artifacts.apis.io/farmako-healthcare/vendors/farmako-healthcare-vendors.yml
  title: ''
  type: Vendors
  url: vendors/farmako-healthcare-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/farmako
- group: auth
  href: https://artifacts.apis.io/farmako-healthcare/security/farmako-healthcare-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/farmako-healthcare-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://farmako.ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/14597491
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/FarmakoIn
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/FarmakoIN
created: '2026-12-16'
description: Farmako Healthcare is a Gurugram, India based, Y Combinator-backed (Summer 2020) health company running a 30-minute medicine delivery service from its own optimized pharmacy stores, with internal tools for fast prescription processing. Per its YC profile it also offers APIs and an SDK that let doctors, teleconsultation apps, EMR providers, hospitals and insurers run a virtual pharmacy and deliver medicines to patients over WhatsApp or an app, and it previously built health-record products around ABHA Health ID. Its website farmako.ai sits behind a Cloudflare bot challenge.
image: https://bookface-images.s3.amazonaws.com/small_logos/7b367d28549e4be7a52f8235ec629bfb6869fc48.png
layout: provider
modified: '2026-12-16'
name: Farmako Healthcare
nav: Providers
network: true
overview: Farmako Healthcare is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Pharmacy, Medicine Delivery, and Health Records.
random_paper: 23
score:
  band: minimal
  composite: 3.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.65
      facet: regulatory
      mean: 12.1
      score: 1.1
      weight: 0.15
    base: 5.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.79
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Farmako Healthcare Domain Security
  slug: farmako-healthcare-domain-security
  summary_line: TLSv1.3 · DMARC
slug: farmako-healthcare
tags:
- Company
- Healthcare
- Pharmacy
- Medicine Delivery
- Health Records
- India
- Y Combinator
website: https://farmako.ai
---
