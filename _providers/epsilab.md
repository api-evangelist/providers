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
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API behind the Epsilab RL Environment Hub and Marketplace, used by the official epsilab Python SDK and CLI to search, run and deploy RL environments, run evaluations and export training data (GRP
  name: Epsilab RL Environment Hub API
  slug: epsilab-hub-api
artifact_total: 6
common:
- group: build
  href: https://artifacts.apis.io/epsilab/cli/epsilab-cli.yml
  title: ''
  type: CLI
  url: cli/epsilab-cli.yml
- group: design
  href: https://artifacts.apis.io/epsilab/conventions/epsilab-conventions.yml
  title: ''
  type: Conventions
  url: conventions/epsilab-conventions.yml
- group: auth
  href: https://artifacts.apis.io/epsilab/security/epsilab-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/epsilab-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/epsilab/authentication/epsilab-authentication.yml
  title: ''
  type: Authentication
  url: authentication/epsilab-authentication.yml
- group: operate
  href: https://artifacts.apis.io/epsilab/lifecycle/epsilab-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/epsilab-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/epsilab/lifecycle/epsilab-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/epsilab-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/epsilab/errors/epsilab-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/epsilab-error-codes.yml
- group: other
  href: https://artifacts.apis.io/epsilab/hosts/epsilab-hosts.yml
  title: ''
  type: Hosts
  url: hosts/epsilab-hosts.yml
- group: build
  href: https://artifacts.apis.io/epsilab/integrations/epsilab-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/epsilab-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/epsilab/vendors/epsilab-vendors.yml
  title: ''
  type: Vendors
  url: vendors/epsilab-vendors.yml
- group: build
  href: https://artifacts.apis.io/epsilab/packages/epsilab-packages.yml
  title: ''
  type: SDKs
  url: packages/epsilab-packages.yml
- group: build
  href: https://artifacts.apis.io/epsilab/packages/epsilab-packages.yml
  title: ''
  type: Packages
  url: packages/epsilab-packages.yml
- group: company
  title: ''
  type: Website
  url: https://epsilab.com
- group: company
  title: ''
  type: Blog
  url: https://epsilab.com/blog/hello-from-the-training-grounds
- group: start
  title: ''
  type: Login
  url: https://app.epsilab.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/epsilabai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/epsilab/
- group: auth
  href: https://artifacts.apis.io/epsilab/security/epsilab-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/epsilab-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/epsilab/security/epsilab-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/epsilab-domain-security.yml
created: '2026-12-15'
description: Epsilab is a Y Combinator-backed company building long-horizon reinforcement learning (RL) environments for training AI agents. Its RL Environment Hub (app.epsilab.com) lets teams run isolated agent sessions, compare agent performance, and export governed training data in GRPO, DPO and KTO formats for fine-tuning; a Python SDK and CLI (epsilab on PyPI) works with the hub and its environment marketplace.
image: https://epsilab.com/images/logo_w_tagline.png
layout: provider
modified: '2026-12-15'
name: Epsilab
nav: Providers
network: true
overview: 'Epsilab is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Reinforcement Learning, and Training Data.


  Epsilab''s developer surface includes CLI, authentication, engineering blog, and 16 more developer resources.'
plans:
- name: Epsilab Plans Pricing
  plan_count: 0
  slug: epsilab-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: Epsilab Rate Limits
  slug: epsilab-rate-limits
score:
  band: emerging
  composite: 19.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 15.1
      score: 18.1
      weight: 0.15
    base: 19.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.86
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.3
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 66.1
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Epsilab Authentication
  slug: epsilab-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Epsilab Domain Security
  slug: epsilab-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Epsilab Vulnerability Disclosure
  slug: epsilab-vulnerability-disclosure
  summary_line: no policy recorded
slug: epsilab
tags:
- Company
- Artificial Intelligence
- AI Agents
- Reinforcement Learning
- Training Data
- Machine Learning
- Y Combinator
website: https://epsilab.com
---
