---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    auth_clarity: false
    cli: false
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
    mcp_server: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 10.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/oldweb-tech/mcp/oldweb-tech-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/oldweb-tech-hosted-mcp.yml
- group: other
  href: https://artifacts.apis.io/oldweb-tech/hosts/oldweb-tech-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oldweb-tech-hosts.yml
- group: auth
  href: https://artifacts.apis.io/oldweb-tech/security/oldweb-tech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oldweb-tech-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://oldweb.tech/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://oldweb.tech/privacy.html
- group: other
  href: https://artifacts.apis.io/oldweb-tech/privacy/oldweb-tech-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/oldweb-tech-privacy-policy.yml
coverage:
  checked: '2026-10-29'
  detail: The site offers only offline browser utilities and no developer program or public API.
  evidence:
  - status: 200
    url: https://oldweb.tech/
  reason: not-a-software-company
  state: none
created: '2026-10-29'
description: OldWeb LLC operates the website oldweb.tech, offering a collection of fast, cookie‑free browser utilities that run entirely offline. The tools include a subnet calculator, CIDR converter, regex tester, JWT decoder, hash generators, paycheck and loan calculators, PDF utilities, and more. All processing happens in the user’s browser with no cookies or data storage, providing privacy‑focused network and developer utilities.
image: https://oldweb.tech/logo/og-image.png
layout: provider
modified: '2026-10-29'
name: oldweb-tech
nav: Providers
network: true
overview: oldweb-tech is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Networks, Utilities, Offline, Privacy, and Tools.
random_paper: 22
rate_limits:
- limit_count: 0
  name: oldweb-tech Rate Limits
  slug: oldweb-tech-rate-limits
score:
  band: minimal
  composite: 6.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 13.2
      score: 5.0
      weight: 0.15
    base: 7.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.5
  coverage:
    artifact_dirs: 21
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.5
  provenance:
    conformance: unknown
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/oldweb-tech/oldweb-tech-2026-11-03T140514.png
security:
- kind: authentication
  name: oldweb-tech Authentication
  slug: oldweb-tech-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: oldweb-tech Domain Security
  slug: oldweb-tech-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: oldweb-tech
tags:
- Networks
- Utilities
- Offline
- Privacy
- Tools
website: https://oldweb.tech/
---
