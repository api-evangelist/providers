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
    consent_identity: deployed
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
  score: 3.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/nepternship-com/mcp/nepternship-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nepternship-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/nepternship-com/hosts/nepternship-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nepternship-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/nepternship-com/vendors/nepternship-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nepternship-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nepternship.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nepternship.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/nepternship-com/security/nepternship-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nepternship-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nepternship.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://www.nepternship.com/mcp
  - status: 200
    url: https://nepternship.com/
  reason: no-developer-program
  state: none
created: '2026-11-19'
description: Nepternship is a networking marketplace that pairs students and recent graduates with internships, jobs, and professional connections at their dream companies. It offers a platform for career discovery, mentorship, and talent acquisition, facilitating meaningful connections between emerging talent and employers across various industries.
image: https://www.nepternship.com/og/home
layout: provider
mcp_servers:
- description: Remote MCP server at www.nepternship.com.
  name: Nepternship MCP Server
  slug: nepternship-com-mcp-yml
modified: '2026-11-19'
name: Nepternship
nav: Providers
network: true
overview: Nepternship is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Marketplace, Careers, Networking, Internships, and Job.
random_paper: 4
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.97
      facet: regulatory
      mean: 18.4
      score: 11.9
      weight: 0.15
    base: 8.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.6
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 0.0
    discoverability: 51.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Nepternship Domain Security
  slug: nepternship-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nepternship-com
tags:
- Marketplace
- Careers
- Networking
- Internships
- Job
- Education
website: https://www.nepternship.com/
---
