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
    mcp_server: documented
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
  score: 0.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/lynxight/llms/lynxight-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lynxight-llms.txt
- group: agent
  href: https://artifacts.apis.io/lynxight/mcp/lynxight-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lynxight-mcp.yml
- group: other
  href: https://artifacts.apis.io/lynxight/hosts/lynxight-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lynxight-hosts.yml
- group: other
  href: https://artifacts.apis.io/lynxight/vendors/lynxight-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lynxight-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lynxight.com/terms-and-conditions-au
- group: auth
  href: https://artifacts.apis.io/lynxight/security/lynxight-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lynxight-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lynxight.com
- group: company
  title: ''
  type: Blog
  url: https://www.lynxight.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lynxight.com/legal/privacy-policy-website
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lynxight.com/legal/privacy-policy-pools
- group: other
  title: ''
  type: Accessibility
  url: https://www.lynxight.com/legal/accessibility
- group: operate
  title: ''
  type: Support
  url: https://success.lynxight.com/en/support/tickets/new
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lynxight/
coverage:
  checked: '2026-12-06'
  detail: Provider's website and subdomains return no machine‑readable API specifications despite public documentation links.
  evidence:
  - status: 404
    url: https://api.lynxight.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-06'
description: Lynxight provides AI‑powered pool safety solutions for commercial and community swimming facilities. Their platform uses standard security cameras to deliver real‑time alerts, analytics, and operational insights, helping lifeguards, facility managers, and owners protect swimmers and streamline pool operations across multiple sites worldwide.
image: https://cdn.prod.website-files.com/69675a5d4238a49d47b5702d/69889ad7f78668db95af8b0a_80f8811fb152f24aca229412c1547240_LYNX_1200X630.png
layout: provider
mcp_servers:
- description: Remote MCP server at success.lynxight.com.
  name: Lynxight MCP Server
  slug: lynxight-mcp-yml
modified: '2026-12-06'
name: Lynxight
nav: Providers
network: true
overview: 'Lynxight is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Safety, Pools, Aquatics, and Monitoring.


  Lynxight''s developer surface includes engineering blog, support, and 11 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 10.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.87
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
    developer_ergonomics: 7.0
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lynxight/lynxight-2026-12-08T225628.png
security:
- kind: domain-security
  name: Lynxight Domain Security
  slug: lynxight-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: lynxight
tags:
- Artificial Intelligence
- Safety
- Pools
- Aquatics
- Monitoring
website: https://www.lynxight.com
---
