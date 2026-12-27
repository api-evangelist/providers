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
  title: BT Group
  type: ParentCompany
  url: https://apis.io/providers/bt-com/
- group: auth
  href: https://artifacts.apis.io/counterpane/security/counterpane-domain-security.yml
  title: Counterpane domain security posture (probed)
  type: DomainSecurity
  url: security/counterpane-domain-security.yml
created: '2026-07-17'
description: 'Counterpane Internet Security, Inc. was a managed security services provider founded by cryptographer Bruce Schneier, growing out of his Counterpane Systems cryptography consultancy. Counterpane pioneered Managed Security Monitoring (MSM) — outsourced, 24x7 human-staffed security operations centers that monitored customer networks and devices for intrusions, rather than selling security products. It was venture-backed, with Accel among its investors, and was acquired by BT Group in 2006, after which its operations were folded into BT''s managed security business. The company is defunct as an independent entity: it operates no product, developer portal, documentation, SDKs, or API surface today. As of the 2026-07-20 enrichment probe, counterpane.com resolves (209.17.116.163, Network Solutions nameservers) but refuses HTTPS on port 443, and plain HTTP redirects to https://www.schneier.com/ — Bruce Schneier''s personal site. www.counterpane.com returns HTTP 404. There is no MX,
  SPF, DMARC, or CAA record on the domain. This profile is retained as a historical record; there is no API surface to enrich.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/counterpane.png
layout: provider
modified: '2026-07-20'
name: Counterpane
nav: Providers
network: true
overview: Counterpane is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, Managed Security Services, Security Monitoring, and Defunct.
random_paper: 28
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 1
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
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Counterpane Domain Security
  slug: counterpane-domain-security
  summary_line: no transport/DNS hardening detected
slug: counterpane
tags:
- Company
- Cybersecurity
- Managed Security Services
- Security Monitoring
- Defunct
- Acquired
- Historical
---
