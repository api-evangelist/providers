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
    auth_clarity: false
    cli: na
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 10.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/usegrowo-com/security/usegrowo-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/usegrowo-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/usegrowo-com/conformance/usegrowo-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/usegrowo-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/usegrowo-com/llms/usegrowo-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/usegrowo-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/usegrowo-com/mcp/usegrowo-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/usegrowo-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/usegrowo-com/well-known/usegrowo-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/usegrowo-com-security.txt
- group: agent
  href: https://artifacts.apis.io/usegrowo-com/well-known/usegrowo-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/usegrowo-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/usegrowo-com/hosts/usegrowo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/usegrowo-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/usegrowo-com/vendors/usegrowo-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/usegrowo-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://usegrowo.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://usegrowo.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://usegrowo.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://usegrowo.com/guides/feeding-tracker
- group: auth
  href: https://artifacts.apis.io/usegrowo-com/security/usegrowo-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/usegrowo-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/usegrowo-com/security/usegrowo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/usegrowo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://usegrowo.com/
coverage:
  checked: '2026-11-27'
  detail: The site provides no developer documentation or machine‑readable API specifications.
  evidence:
  - status: 200
    url: https://usegrowo.com
  reason: not-a-software-company
  state: none
created: '2026-11-27'
description: Growo provides a baby and child growth tracking platform offering calculators for percentile, growth charts, sleep, feeding, and developmental milestones. Built by pediatric physician Dr. Baris Ozturk, the service delivers free WHO and CDC based tools via web and mobile apps, and offers an MCP server for AI assistants to access the same data without authentication.
image: https://usegrowo.com/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.usegrowo.com.
  name: Growo MCP Server
  slug: usegrowo-com-mcp-yml
modified: '2026-11-27'
name: Growo
nav: Providers
network: true
overview: 'Growo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Baby, Parenting, Health, Growth Tracking, and Mobile App.


  Growo''s developer surface includes pricing, documentation, and 13 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 18.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.52
      facet: regulatory
      mean: 12.1
      score: 22.2
      weight: 0.15
    base: 17.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.72
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 68.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.7
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Health
    regime_id: health
    score: 22.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Growo Domain Security
  slug: usegrowo-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Growo Vulnerability Disclosure
  slug: usegrowo-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: usegrowo-com
tags:
- Baby
- Parenting
- Health
- Growth Tracking
- Mobile App
website: https://usegrowo.com/
---
