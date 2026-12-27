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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/ce-net-com/llms/ce-net-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ce-net-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/ce-net-com/well-known/ce-net-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ce-net-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/ce-net-com/hosts/ce-net-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ce-net-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ce-net-com/vendors/ce-net-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ce-net-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ce-net.com/terms/
- group: auth
  title: ''
  type: Security
  url: https://ce-net.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://apps.ce-net.com/privacy
- group: auth
  href: https://artifacts.apis.io/ce-net-com/security/ce-net-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ce-net-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ce-net.com/
- group: commercial
  href: https://artifacts.apis.io/ce-net-com/terms/ce-net-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ce-net-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ce-net-com/privacy/ce-net-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ce-net-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ce-net-com/eligibility/ce-net-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ce-net-com-eligibility.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://ce-net.com/
  reason: no-developer-program
  state: none
created: '2026-11-04'
description: CE-Net is the public cell network offering a single MCP address that provides typed cells, capabilities, and shared compute. It enables any person or agent to access tools, results, and compute across a decentralized network. The platform includes Huebot, Trana, and compute services, with a focus on openness and community-driven development. Users can request beta access, explore the MCP endpoint at /mcp, and engage with the network via various tools and APIs.
image: https://design.ce-net.com/v1/logo/ce-net-og.png
layout: provider
modified: '2026-11-04'
name: CE-Net
nav: Providers
network: true
overview: CE-Net is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Networks, MCP, Compute, and Open Source.
random_paper: 16
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 15.1
      score: 19.6
      weight: 0.15
    base: 12.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.99
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 13.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: CE-Net Domain Security
  slug: ce-net-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ce-net-com
tags:
- Company
- Networks
- MCP
- Compute
- Open Source
website: https://ce-net.com/
---
