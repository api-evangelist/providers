---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/nodecommand-app/plans/nodecommand-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nodecommand-app-plans-pricing.yml
- group: auth
  title: ''
  type: Security
  url: https://nodecommand.app/privacy.html
- group: agent
  href: https://artifacts.apis.io/nodecommand-app/llms/nodecommand-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nodecommand-app-llms.txt
- group: auth
  href: https://artifacts.apis.io/nodecommand-app/well-known/nodecommand-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nodecommand-app-security.txt
- group: auth
  href: https://artifacts.apis.io/nodecommand-app/well-known/nodecommand-app-dash-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nodecommand-app-dash-security.txt
- group: agent
  href: https://artifacts.apis.io/nodecommand-app/well-known/nodecommand-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nodecommand-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/nodecommand-app/hosts/nodecommand-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nodecommand-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/nodecommand-app/vendors/nodecommand-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nodecommand-app-vendors.yml
- group: auth
  href: https://artifacts.apis.io/nodecommand-app/security/nodecommand-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nodecommand-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nodecommand-app/security/nodecommand-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nodecommand-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nodecommand.app/
- group: commercial
  title: ''
  type: Pricing
  url: https://nodecommand.app/pricing.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nodecommand.app/privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nodecommand.app/terms.html
- group: operate
  title: ''
  type: Support
  url: https://dash.nodecommand.app/dashboard
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/huseyincig/NodeCommand
coverage:
  checked: '2026-11-19'
  detail: No OpenAPI or other machine‑readable spec found at api.nodecommand.app despite probing.
  evidence:
  - status: 0
    url: https://api.nodecommand.app/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: Node Command provides a platform that lets users operate machines via AI-driven natural language commands. It supports Windows, macOS, and Linux hosts, offering outbound TLS connections with zero inbound ports. The service includes audit logs, multi‑tenant isolation, and a governed MCP gateway, ensuring data privacy and no AI training on user commands. Pricing plans range from a free tier to paid options for larger fleets, and the platform integrates with popular AI clients like OpenAI and Anthropic.
image: https://nodecommand.app/img/og-preview.png
layout: provider
modified: '2026-11-19'
name: Node Command
nav: Providers
network: true
overview: 'Node Command is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Platform, Machine-Operations, Multi-Tenant, and Security.


  Node Command''s developer surface includes pricing, support, and 14 more developer resources.'
plans:
- name: Node Command Plans Pricing
  plan_count: 3
  slug: nodecommand-app-plans-pricing
random_paper: 3
score:
  band: emerging
  composite: 20.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.09
      facet: regulatory
      mean: 15.1
      score: 22.4
      weight: 0.15
    base: 19.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.72
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 66.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Node Command Domain Security
  slug: nodecommand-app-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Node Command Vulnerability Disclosure
  slug: nodecommand-app-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: nodecommand-app
tags:
- Artificial Intelligence
- Platform
- Machine-Operations
- Multi-Tenant
- Security
- Automation
website: https://nodecommand.app/
---
