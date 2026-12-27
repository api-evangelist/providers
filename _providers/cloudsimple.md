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
  href: https://artifacts.apis.io/cloudsimple/hosts/cloudsimple-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/cloudsimple-hosts.yml
- group: auth
  href: https://artifacts.apis.io/cloudsimple/security/cloudsimple-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cloudsimple-domain-security.yml
coverage:
  checked: '2026-12-20'
  detail: 'Marked dead 2026-12-20: cloudsimple.com does not respond; CloudSimple was acquired by Google in 2019.'
  evidence:
  - status: no response
    url: https://cloudsimple.com
  reason: defunct
  state: none
created: '2026-07-17'
description: CloudSimple was an enterprise software company that ran secure, dedicated VMware workloads (VMware Cloud Foundation - vSphere, vSAN, NSX) as a managed service on public clouds, originally partnering with Google Cloud and Microsoft Azure. Google Cloud acquired CloudSimple in November 2019 and folded the technology into Google Cloud VMware Engine; the standalone company, product, and developer surface no longer exist. The former domain (cloudsimple.com) resolves to a Google-owned IP but serves no live website, documentation, or API. This profile was surfaced as a portfolio company of Mayfield and Redpoint Ventures and remains in the API Evangelist network as a historical / defunct-provider record; there is no active API surface to enrich.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cloudsimple.png
layout: provider
modified: '2026-07-18'
name: Cloudsimple
nav: Providers
network: true
overview: Cloudsimple is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Defunct, Acquired, Cloud Computing, and VMware.
random_paper: 25
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 8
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
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: no_resolvable_host
  previous_composite: 0.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Cloudsimple Domain Security
  slug: cloudsimple-domain-security
  summary_line: DMARC
slug: cloudsimple
tags:
- Company
- Defunct
- Acquired
- Cloud Computing
- VMware
- Virtualization
- Google Cloud
---
