---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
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
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 2
  name: Scrapybara Agentic Access
  operation_count: 32
  slug: scrapybara-agentic-access
  summary_line: 32 operations · 22 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.scrapybara.com/v1
  baseurl_source: declared
  description: The Auth States API from Scrapybara — 4 operation(s) for auth states.
  name: Scrapybara Auth States API
  slug: scrapybara-auth-states-api
- baseURL: https://api.scrapybara.com/v1
  baseurl_source: declared
  description: The Browser API from Scrapybara — 4 operation(s) for browser.
  name: Scrapybara Browser API
  slug: scrapybara-browser-api
- baseURL: https://api.scrapybara.com/v1
  baseurl_source: declared
  description: The Code Execution API from Scrapybara — 2 operation(s) for code execution.
  name: Scrapybara Code Execution API
  slug: scrapybara-code-execution-api
- baseURL: https://api.scrapybara.com/v1
  baseurl_source: declared
  description: The Computer Actions API from Scrapybara — 3 operation(s) for computer actions.
  name: Scrapybara Computer Actions API
  slug: scrapybara-computer-actions-api
- baseURL: https://api.scrapybara.com/v1
  baseurl_source: declared
  description: The Environment API from Scrapybara — 1 operation(s) for environment.
  name: Scrapybara Environment API
  slug: scrapybara-environment-api
- baseURL: https://api.scrapybara.com/v1
  baseurl_source: declared
  description: The Filesystem API from Scrapybara — 3 operation(s) for filesystem.
  name: Scrapybara Filesystem API
  slug: scrapybara-filesystem-api
- baseURL: https://api.scrapybara.com/v1
  baseurl_source: declared
  description: The Instances API from Scrapybara — 6 operation(s) for instances.
  name: Scrapybara Instances API
  slug: scrapybara-instances-api
- baseURL: https://api.scrapybara.com/v1
  baseurl_source: declared
  description: The Notebook API from Scrapybara — 6 operation(s) for notebook.
  name: Scrapybara Notebook API
  slug: scrapybara-notebook-api
artifact_total: 24
collections:
- collection_type: open
  name: Scrapybara Auth States API
  slug: open-scrapybara-auth-states-api
- collection_type: open
  name: Scrapybara Auth States Browser API
  slug: open-scrapybara-browser-api
- collection_type: open
  name: Scrapybara Auth States Code Execution API
  slug: open-scrapybara-code-execution-api
- collection_type: open
  name: Scrapybara Auth States Computer Actions API
  slug: open-scrapybara-computer-actions-api
- collection_type: open
  name: Scrapybara Auth States Environment API
  slug: open-scrapybara-environment-api
- collection_type: open
  name: Scrapybara Auth States Filesystem API
  slug: open-scrapybara-filesystem-api
- collection_type: open
  name: Scrapybara Auth States Instances API
  slug: open-scrapybara-instances-api
- collection_type: open
  name: Scrapybara Auth States Notebook API
  slug: open-scrapybara-notebook-api
- collection_type: open
  name: Scrapybara API
  slug: open-scrapybara
common:
- group: other
  href: https://artifacts.apis.io/scrapybara/capabilities/scrapybara-capability-edges.yml
  title: Scrapybara Business Capability Map
  type: CapabilityMap
  url: capabilities/scrapybara-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/scrapybara/agentic-access/scrapybara-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/scrapybara-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/scrapybara/security/scrapybara-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scrapybara-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/scrapybara/authentication/scrapybara-authentication.yml
  title: ''
  type: Authentication
  url: authentication/scrapybara-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/scrapybara
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/scrapybara
- group: company
  title: ''
  type: Website
  url: https://scrapybara.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.scrapybara.com
- group: commercial
  href: https://artifacts.apis.io/scrapybara/plans/scrapybara-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/scrapybara-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/scrapybara/rate-limits/scrapybara-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/scrapybara-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/scrapybara/finops/scrapybara-finops.yml
  title: ''
  type: FinOps
  url: finops/scrapybara-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://scrapybara.com/blog
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/scrapybara/agent-skills
created: '2026-07-01'
description: Scrapybara provides virtual desktops for AI agents - remote Ubuntu, browser, and Windows instances that computer-use models can see and control. A single x-api-key REST API starts and manages cloud instances, streams the desktop, runs computer / keyboard / mouse actions, drives Chromium over Playwright CDP, executes bash and code, manages the filesystem and Jupyter notebooks, and saves reusable browser auth states.
finops:
- has_sources: true
  method: generated
  name: Scrapybara Finops
  primary_unit: ''
  service_category: Compute
  slug: scrapybara-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/scrapybara.png
layout: provider
modified: '2026-07-01'
name: Scrapybara
nav: Providers
network: true
overview: 'Scrapybara publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Auth States API, Browser API, Code Execution API, and 5 more. Tagged areas include AI Agents, Virtual Desktops, Computer Use, Browser Automation, and Code Execution.


  The Scrapybara catalog on APIs.io includes 1 Spectral governance ruleset.


  Scrapybara''s developer surface includes authentication, documentation, engineering blog, and 10 more developer resources.'
plans:
- name: Scrapybara Plans Pricing
  plan_count: 4
  slug: scrapybara-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 4
  name: Scrapybara Rate Limits
  slug: scrapybara-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Scrapybara API Rules
  rule_count: 61
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 2
  slug: scrapybara-rules
score:
  band: thin
  composite: 28.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.78
  coverage:
    artifact_dirs: 16
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 49.5
    developer_ergonomics: 36.5
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 28.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/scrapybara/scrapybara-2026-09-02T154602.png
security:
- kind: authentication
  name: Scrapybara Authentication
  slug: scrapybara-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Scrapybara Domain Security
  slug: scrapybara-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: scrapybara
tags:
- AI Agents
- Virtual Desktops
- Computer Use
- Browser Automation
- Code Execution
website: https://scrapybara.com/
---
