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
    consent_identity: signal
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
  score: 1.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  title: ''
  type: Security
  url: https://clarity.com/vdp
- group: agent
  href: https://artifacts.apis.io/hellocare.ai/mcp/hellocare.ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hellocare.ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/hellocare.ai/hosts/hellocare.ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hellocare.ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/hellocare.ai/vendors/hellocare.ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hellocare.ai-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://hellocare.ai/help
- group: auth
  href: https://artifacts.apis.io/hellocare.ai/security/hellocare.ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hellocare.ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hellocare.ai/security/hellocare.ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hellocare.ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hellocare.ai
- group: company
  title: ''
  type: Blog
  url: https://hellocare.ai/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hellocare.ai/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hellocare.ai/privacy-policy
coverage:
  checked: '2026-12-03'
  detail: No public developer documentation or machine-readable API contracts were found on hellocare.ai.
  evidence:
  - status: 200
    url: https://hellocare.ai
  reason: no-developer-program
  state: none
created: '2026-12-03'
description: Hellocare.ai provides a virtual nursing platform that boosts healthcare efficiency through telehealth, remote patient monitoring, AI-driven patient observation, and digital clinic solutions. Their services include virtual nursing, telemedicine carts, AI-powered fall detection, and comprehensive remote examination kits for hospitals, home care, and primary care settings. The platform integrates messaging, video calling, and workflow management to streamline patient care and improve outcomes across multiple care environments.
image: https://hellocare.ai/hubfs/meta_logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at hellocare.ai.
  name: Hellocare.ai MCP Server
  slug: hellocare-ai-mcp-yml
modified: '2026-12-03'
name: Hellocare.ai
nav: Providers
network: true
overview: 'Hellocare.ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Telehealth, Virtual Nursing, Remote Patient Monitoring, Digital Clinic, and Healthcare Software.


  Hellocare.ai''s developer surface includes support, engineering blog, and 9 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.83
      facet: regulatory
      mean: 12.1
      score: 17.6
      weight: 0.15
    base: 11.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.03
  coverage:
    artifact_dirs: 9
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
    discoverability: 51.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hellocare.ai/hellocare.ai-2026-12-08T214258.png
security:
- kind: domain-security
  name: Hellocare.ai Domain Security
  slug: hellocare.ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Hellocare.ai Vulnerability Disclosure
  slug: hellocare.ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: hellocare.ai
tags:
- Telehealth
- Virtual Nursing
- Remote Patient Monitoring
- Digital Clinic
- Healthcare Software
- Medical Devices
- AI-Healthcare
- Hospital Solutions
website: https://hellocare.ai
---
