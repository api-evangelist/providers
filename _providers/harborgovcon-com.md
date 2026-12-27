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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/harborgovcon-com/llms/harborgovcon-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/harborgovcon-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/harborgovcon-com/well-known/harborgovcon-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/harborgovcon-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/harborgovcon-com/hosts/harborgovcon-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/harborgovcon-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/harborgovcon-com/vendors/harborgovcon-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/harborgovcon-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.harborgovcon.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.harborgovcon.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://www.harborgovcon.com/blog
- group: auth
  href: https://artifacts.apis.io/harborgovcon-com/security/harborgovcon-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/harborgovcon-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.harborgovcon.com/
coverage:
  checked: '2026-11-11'
  detail: Documentation is only available via a JavaScript-rendered portal at https://port.harborgovcon.com/api with no machine‑readable spec.
  evidence:
  - status: 200
    url: https://port.harborgovcon.com/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-10'
description: HARBOR builds Helm – a private AI workspace for federal contractors. It offers secure AI model deployment, approval workflows, and immutable records for compliance. The platform targets government contracting, emphasizing FedRAMP readiness, veteran and minority ownership, and data sovereignty for sensitive workloads.
image: https://www.harborgovcon.com/og/og-home-light.png
layout: provider
modified: '2026-11-10'
name: HARBOR Initiative LLC
nav: Providers
network: true
overview: 'HARBOR Initiative LLC is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include GovCon, Artificial Intelligence, Secure Workspace, Veteran Owned, and Minority Owned.


  HARBOR Initiative LLC''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 9.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 9.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.42
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 9.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/harborgovcon-com/harborgovcon-com-2026-12-08T213916.png
security:
- kind: domain-security
  name: HARBOR Initiative LLC Domain Security
  slug: harborgovcon-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: harborgovcon-com
tags:
- GovCon
- Artificial Intelligence
- Secure Workspace
- Veteran Owned
- Minority Owned
website: https://www.harborgovcon.com/
---
