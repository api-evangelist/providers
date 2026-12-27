---
access_model:
  confidence: high
  label: Free · Requires approval
  onboarding: approval
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    auth_clarity: bearer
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 9.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Keyless remote MCP server (streamable HTTP) for creating avatars - list styles, templates and attributes, random or attribute-built avatars, a deterministic avatar for a name, share links and PNG/SVG/
  name: createavataaars MCP Server
  slug: createavataaars-mcp-server
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/createavataaars-com/rate-limits/createavataaars-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/createavataaars-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/createavataaars-com/plans/createavataaars-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/createavataaars-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/createavataaars-com/conventions/createavataaars-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/createavataaars-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/createavataaars-com/authentication/createavataaars-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/createavataaars-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/createavataaars-com/mcp/createavataaars-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/createavataaars-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/createavataaars-com/hosts/createavataaars-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/createavataaars-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/createavataaars-com/vendors/createavataaars-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/createavataaars-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/createavataaars-com/security/createavataaars-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/createavataaars-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://createavataaars.com/
- group: docs
  title: MCP server setup and tool list
  type: Documentation
  url: https://createavataaars.com/mcp
- group: commercial
  title: ''
  type: TermsOfService
  url: https://createavataaars.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://createavataaars.com/privacy
- group: other
  title: ''
  type: Imprint
  url: https://createavataaars.com/imprint
- group: other
  title: Kurcz Software GmbH
  type: ParentCompany
  url: https://kurczsoftware.com
- group: commercial
  href: https://artifacts.apis.io/createavataaars-com/terms/createavataaars-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/createavataaars-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/createavataaars-com/privacy/createavataaars-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/createavataaars-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/createavataaars-com/eligibility/createavataaars-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/createavataaars-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/createavataaars-com/data-license/createavataaars-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/createavataaars-com-data-license.yml
created: '2026-11-04'
description: createavataaars (createavataaars.com) is a free web avatar maker from Kurcz Software GmbH (Stuttgart, Germany) that creates profile pictures in seven illustrated styles - Avataaars by Pablo Stanley, Notionists, Lorelei, Adventurer, Adventurer Neutral, Big Smile and Thumbs - remixed for the web by DiceBear. Users pick a template, change any part and download it; a free Kurcz account removes the five-per-day limit. It publishes a keyless remote MCP server at https://createavataaars.com/mcp (tools such as list_styles, list_templates, random_avatar, create_avatar, avatar_for_name, share_link); its /api page states there is no REST API yet and offers a waitlist.
image: https://createavataaars.com/icon.svg
layout: provider
mcp_servers:
- description: Remote MCP server at createavataaars.com over streamable HTTP; 11 tools listed.
  name: createavataaars MCP Server
  slug: createavataaars
modified: '2026-11-04'
name: createavataaars
nav: Providers
network: true
overview: 'createavataaars is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Avatars, Avatar Generator, Profile Pictures, and Illustration.


  createavataaars'' developer surface includes authentication, documentation, and 16 more developer resources.'
plans:
- name: createavataaars Plans Pricing
  plan_count: 2
  slug: createavataaars-com-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 1
  name: createavataaars Rate Limits
  slug: createavataaars-com-rate-limits
score:
  band: emerging
  composite: 22.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 22.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.86
  coverage:
    artifact_dirs: 16
    catalog_earned: 53.0
    catalog_earned_first_party: 16.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 68.3
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.9
  provenance:
    mcp: first-party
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
security:
- kind: authentication
  name: createavataaars Authentication
  slug: createavataaars-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: createavataaars Domain Security
  slug: createavataaars-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: createavataaars-com
tags:
- Company
- Avatars
- Avatar Generator
- Profile Pictures
- Illustration
- MCP
- AI Agents
website: https://createavataaars.com/
---
