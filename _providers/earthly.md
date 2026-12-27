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
    agent_skills: verified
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
  score: 3.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/earthly/earthly/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/earthly/earthly/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/earthly/earthly/blob/main/code-of-conduct.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/earthly/earthly/blob/main/CONTRIBUTING.md
- group: commercial
  title: MPL-2.0
  type: License
  url: https://github.com/earthly/earthly/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/earthly/security/earthly-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/earthly-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/earthly/security/earthly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/earthly-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/earthly-technologies
- group: company
  title: ''
  type: Website
  url: https://earthly.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.earthly.dev/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.earthly.dev/basics
- group: build
  title: ''
  type: GitHub
  url: https://github.com/earthly
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/earthly/earthly
- group: company
  title: ''
  type: Blog
  url: https://earthly.dev/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://earthly.dev/pricing
- group: start
  title: ''
  type: Signup
  url: https://cloud.earthly.dev/login
- group: operate
  title: ''
  type: Community
  url: https://earthly.dev/slack
- group: docs
  title: ''
  type: Documentation
  url: https://docs-lunar.earthly.dev/
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.earthly.dev/llms.txt
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/earthly/skills
created: '2026-03-26'
description: Earthly is an open source build automation tool that combines the best of Dockerfiles and Makefiles into a single, consistent build system, providing reproducible builds that run the same way on a developer laptop as they do in CI. Earthly Cloud and Earthly Lunar extend the open source CLI with hosted runners and code governance guardrails. No public REST or GraphQL API has been published; integration is via the Earthly CLI and Earthfile build definitions.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/earthly.png
layout: provider
modified: '2026-04-28'
name: Earthly
nav: Providers
network: true
overview: 'Earthly is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Build Automation, CI/CD, Containers, Docker, and Reproducible Builds.


  Earthly''s developer surface includes documentation, getting-started guide, GitHub presence, engineering blog, pricing, signup flow, and 14 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 22.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    - against: base
      contribution: 4.74
      facet: open_source
      score: 65.0
      weight: 0.1
    base: 17.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.23
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 22.6
    discoverability: 55.4
    operational_transparency: 28.6
  open_source:
    applies: true
    score: 65.0
  previous_composite: 22.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/earthly/earthly-2026-06-20T180356.png
security:
- kind: domain-security
  name: Earthly Domain Security
  slug: earthly-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Earthly Vulnerability Disclosure
  slug: earthly-vulnerability-disclosure
  summary_line: no policy recorded
slug: earthly
tags:
- Build Automation
- CI/CD
- Containers
- Docker
- Reproducible Builds
- Open Source
- Developer Tools
website: https://earthly.dev/
---
