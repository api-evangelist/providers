---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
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
    auth_clarity: open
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public Model Context Protocol server (Streamable HTTP) for the Effective Altruism Forum, run by CEA. Agents can full-text search posts, comments, topics, sequences and users, and fetch individual post
  name: EA Forum MCP Server
  slug: ea-forum-mcp
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/the-centre-for-effective-altruism/llms/the-centre-for-effective-altruism-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/the-centre-for-effective-altruism-llms.txt
- group: design
  href: https://artifacts.apis.io/the-centre-for-effective-altruism/conventions/the-centre-for-effective-altruism-conventions.yml
  title: ''
  type: Conventions
  url: conventions/the-centre-for-effective-altruism-conventions.yml
- group: auth
  href: https://artifacts.apis.io/the-centre-for-effective-altruism/authentication/the-centre-for-effective-altruism-authentication.yml
  title: ''
  type: Authentication
  url: authentication/the-centre-for-effective-altruism-authentication.yml
- group: other
  href: https://artifacts.apis.io/the-centre-for-effective-altruism/hosts/the-centre-for-effective-altruism-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/the-centre-for-effective-altruism-hosts.yml
- group: other
  href: https://artifacts.apis.io/the-centre-for-effective-altruism/vendors/the-centre-for-effective-altruism-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/the-centre-for-effective-altruism-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://funds.effectivealtruism.org/terms-and-conditions
- group: other
  title: ''
  type: Leadership
  url: https://funds.effectivealtruism.org/team
- group: auth
  href: https://artifacts.apis.io/the-centre-for-effective-altruism/security/the-centre-for-effective-altruism-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/the-centre-for-effective-altruism-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://effectivealtruism.org
- group: company
  title: ''
  type: Blog
  url: https://www.centreforeffectivealtruism.org/blog
- group: operate
  title: Contact
  type: Support
  url: https://www.centreforeffectivealtruism.org/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.centreforeffectivealtruism.org/privacy
- group: company
  title: ''
  type: Careers
  url: https://www.centreforeffectivealtruism.org/careers
- group: company
  title: ''
  type: About
  url: https://www.centreforeffectivealtruism.org/what-is-cea
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/centre-for-effective-altruism
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/the-centre-for-effective-altruism
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.centreforeffectivealtruism.org/privacy
created: '2026-12-21'
description: The Centre for Effective Altruism (CEA) is a UK charity and company limited by guarantee (registered office Trajan House, Oxford) that supports the effective altruism community. It runs effectivealtruism.org, the EA Global conferences, community health services and the Effective Altruism Forum, a discussion platform for posts, comments, topic pages and sequences. The forum exposes a public, read-only Model Context Protocol server that lets AI agents search and fetch forum content without an account or API key, and publishes an llms.txt describing it.
image: https://www.effectivealtruism.org/preview-2.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at forum.effectivealtruism.org over streamable HTTP; 3 tools listed.
  name: EA Forum MCP server
  slug: ea-forum
modified: '2026-12-24'
name: Centre for Effective Altruism
nav: Providers
network: true
overview: 'Centre for Effective Altruism is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Non-Profit, Effective Altruism, Charity, Community, and Forums.


  Centre for Effective Altruism''s developer surface includes authentication, engineering blog, support, and 14 more developer resources.'
plans:
- name: Centre for Effective Altruism Plans Pricing
  plan_count: 0
  slug: the-centre-for-effective-altruism-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 0
  name: Centre for Effective Altruism Rate Limits
  slug: the-centre-for-effective-altruism-rate-limits
score:
  band: emerging
  composite: 18.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.74
      facet: regulatory
      mean: 15.1
      score: 20.0
      weight: 0.15
    base: 17.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.01
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 76.7
    operational_transparency: 4.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Centre for Effective Altruism Authentication
  slug: the-centre-for-effective-altruism-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Centre for Effective Altruism Domain Security
  slug: the-centre-for-effective-altruism-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: the-centre-for-effective-altruism
tags:
- Non-Profit
- Effective Altruism
- Charity
- Community
- Forums
- MCP
- Philanthropy
- Research
website: http://effectivealtruism.org
---
