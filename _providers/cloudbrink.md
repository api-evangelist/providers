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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Cloudbrink provides edge‑native Personal SASE solutions with APIs documented in the Cloudbrink documentation.
  name: Cloudbrink API
  slug: cloudbrink-api
artifact_total: 2
common:
- group: operate
  href: https://artifacts.apis.io/cloudbrink/changelog/cloudbrink-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cloudbrink-changelog.yml
- group: agent
  href: https://artifacts.apis.io/cloudbrink/llms/cloudbrink-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cloudbrink-llms.txt
- group: agent
  href: https://artifacts.apis.io/cloudbrink/well-known/cloudbrink-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cloudbrink-well-known.yml
- group: other
  href: https://artifacts.apis.io/cloudbrink/hosts/cloudbrink-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cloudbrink-hosts.yml
- group: other
  href: https://artifacts.apis.io/cloudbrink/vendors/cloudbrink-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cloudbrink-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cloudbrink.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://cloudbrink.com/newsroom/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.cloudbrink.com/release-notes
- group: company
  title: ''
  type: Blog
  url: https://cloudbrink.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.cloudbrink.com/configuration/first-time-onboarding
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cloudbrink.com/
- group: auth
  href: https://artifacts.apis.io/cloudbrink/security/cloudbrink-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cloudbrink-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cloudbrink.com/
- group: other
  href: https://artifacts.apis.io/cloudbrink/privacy/cloudbrink-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cloudbrink-privacy-policy.yml
coverage:
  checked: '2026-10-09'
  detail: Documentation is provided as markdown pages without any OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://docs.cloudbrink.com/cloudbrink-overview.md
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-09'
description: Cloudbrink provides edge‑native Personal SASE solutions, delivering high‑performance zero‑trust network access (ZTNA) and personal SD‑WAN for hybrid workforces. Founded in 2019, the Sunnyvale‑based company leverages AI/ML to accelerate cloud, SaaS, and data‑center connectivity, offering secure, low‑latency networking for remote and on‑premise users.
image: https://cloudbrink.com/wp-content/uploads/2025/12/y9DpT.jpg
layout: provider
modified: '2026-10-09'
name: Cloudbrink
nav: Providers
network: true
overview: 'Cloudbrink is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Networking, Cloud, and Software-as-a-Service.


  Cloudbrink''s developer surface includes changelog, engineering blog, getting-started guide, documentation, and 10 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 15.1
      score: 12.6
      weight: 0.15
    base: 15.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.31
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 15.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cloudbrink/cloudbrink-2026-11-03T124457.png
security:
- kind: domain-security
  name: Cloudbrink Domain Security
  slug: cloudbrink-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: cloudbrink
tags:
- Company
- Security
- Networking
- Cloud
- Software-as-a-Service
website: https://cloudbrink.com/
---
