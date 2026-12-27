---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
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
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public API to Dream-1, Dream Labs' World Action Model. A robot control loop sends camera images, the robot's joint state and a task prompt through the dream Python client (DreamClient) and receives ac
  name: Dream API
  slug: dream-api
artifact_total: 5
common:
- group: operate
  href: https://artifacts.apis.io/dream-labs/rate-limits/dream-labs-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dream-labs-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dream-labs/plans/dream-labs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dream-labs-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/dream-labs/cli/dream-labs-cli.yml
  title: ''
  type: CLI
  url: cli/dream-labs-cli.yml
- group: operate
  href: https://artifacts.apis.io/dream-labs/changelog/dream-labs-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/dream-labs-changelog.yml
- group: design
  href: https://artifacts.apis.io/dream-labs/conventions/dream-labs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dream-labs-conventions.yml
- group: start
  href: https://artifacts.apis.io/dream-labs/sandbox/dream-labs-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/dream-labs-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/dream-labs/authentication/dream-labs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dream-labs-authentication.yml
- group: design
  href: https://artifacts.apis.io/dream-labs/lifecycle/dream-labs-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dream-labs-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/dream-labs/errors/dream-labs-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/dream-labs-error-codes.yml
- group: design
  href: https://artifacts.apis.io/dream-labs/conformance/dream-labs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dream-labs-conformance.yml
- group: agent
  href: https://artifacts.apis.io/dream-labs/llms/dream-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dream-labs-llms.txt
- group: agent
  href: https://artifacts.apis.io/dream-labs/well-known/dream-labs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dream-labs-well-known.yml
- group: other
  href: https://artifacts.apis.io/dream-labs/hosts/dream-labs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dream-labs-hosts.yml
- group: other
  href: https://artifacts.apis.io/dream-labs/vendors/dream-labs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dream-labs-vendors.yml
- group: build
  href: https://artifacts.apis.io/dream-labs/packages/dream-labs-packages.yml
  title: ''
  type: SDKs
  url: packages/dream-labs-packages.yml
- group: build
  href: https://artifacts.apis.io/dream-labs/packages/dream-labs-packages.yml
  title: ''
  type: Packages
  url: packages/dream-labs-packages.yml
- group: start
  title: ''
  type: SignUp
  url: https://auth.dreamlabs.ai/sign-up?state=1DNNxQ1MO3uns5l5VrBEmA&redirect_uri=https%3A%2F%2Fplatform.dreamlabs.ai%2Fapi%2Fauth%2Fworkos%2Fcallback&authorization_session_id=01M9XM66HRZKBJHHAT95AVGVSQ
- group: company
  title: ''
  type: Website
  url: https://dreamlabs.ai/
- group: auth
  href: https://artifacts.apis.io/dream-labs/security/dream-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dream-labs-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.dreamlabs.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.dreamlabs.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.dreamlabs.ai/reference/
- group: start
  title: ''
  type: Sandbox
  url: https://dreamlabs.ai/playground/
- group: other
  title: ''
  type: Research
  url: https://dreamlabs.ai/research/
- group: other
  title: ''
  type: Leadership
  url: https://dreamlabs.ai/team/
- group: company
  title: ''
  type: Careers
  url: https://dreamlabs.ai/careers/
- group: operate
  title: ''
  type: Support
  url: mailto:info@dreamlabs.ai
- group: operate
  title: ''
  type: Discord
  url: https://discord.com/invite/Pz9Tkz4pBV
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dreamlabs-ai
- group: other
  title: ''
  type: X
  url: https://x.com/dreamlabs_ai
coverage:
  checked: '2026-12-15'
  detail: Dream Labs documents the Dream API only as the dream Python client (docs.dreamlabs.ai/reference, DreamClient), with no published OpenAPI, AsyncAPI, GraphQL, proto or WSDL on docs.dreamlabs.ai, dev.docs.dreamlabs.ai or platform.dreamlabs.ai, and its docs MCP server answers 401 without a key.
  evidence:
  - status: 200
    url: https://docs.dreamlabs.ai/reference/
  - status: 200
    url: https://dev.docs.dreamlabs.ai/llms.txt
  - status: 200
    url: https://platform.dreamlabs.ai/api
  - status: 401
    url: https://docs.dreamlabs.ai/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-15'
description: Dream Labs builds Dream-1, a general robot brain designed to work across different robots, tasks and environments, including its bimanual YAM arm and popular low-cost arms. Through the Dream API, developers send camera images, the robot's current state and a task prompt, and Dream-1 returns the actions the robot needs to execute it. Dream Labs also offers a Python client, fine-tuning on a few hundred demonstrations, a live Robot Playground for prompting a real robot, and published research. Backed by Kindred Ventures.
image: https://dreamlabs.ai/brand/og/dreamlabs.jpg
layout: provider
modified: '2026-12-15'
name: Dream Labs
nav: Providers
network: true
overview: 'Dream Labs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Artificial Intelligence, Robot Foundation Models, and Machine Learning.


  Dream Labs'' developer surface includes CLI, changelog, sandbox, authentication, signup flow, documentation, getting-started guide, and 23 more developer resources.'
plans:
- name: Dream Labs Plans Pricing
  plan_count: 1
  slug: dream-labs-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 2
  name: Dream Labs Rate Limits
  slug: dream-labs-rate-limits
score:
  band: thin
  composite: 31.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.45
      facet: regulatory
      mean: 15.1
      score: 12.1
      weight: 0.15
    base: 32.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.91
  coverage:
    artifact_dirs: 19
    catalog_earned: 48.0
    catalog_earned_first_party: 16.0
    catalog_gap: 67.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 3.7
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 67.4
    discoverability: 68.3
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.2
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Dream Labs Authentication
  slug: dream-labs-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Dream Labs Domain Security
  slug: dream-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: dream-labs
tags:
- Company
- Robotics
- Artificial Intelligence
- Robot Foundation Models
- Machine Learning
- Fine-Tuning
- Embodied AI
website: https://dreamlabs.ai/
---
