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
    cli: half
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
  score: 2.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for managing SEO agent skills.
  name: SEO Skills API
  slug: seo-skills-api
artifact_total: 3
common:
- group: build
  href: https://artifacts.apis.io/seoskills-sh/cli/seoskills-sh-cli.yml
  title: ''
  type: CLI
  url: cli/seoskills-sh-cli.yml
- group: agent
  href: https://artifacts.apis.io/seoskills-sh/llms/seoskills-sh-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/seoskills-sh-llms.txt
- group: auth
  href: https://artifacts.apis.io/seoskills-sh/well-known/seoskills-sh-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/seoskills-sh-security.txt
- group: agent
  href: https://artifacts.apis.io/seoskills-sh/well-known/seoskills-sh-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/seoskills-sh-well-known.yml
- group: other
  href: https://artifacts.apis.io/seoskills-sh/hosts/seoskills-sh-hosts.yml
  title: ''
  type: Hosts
  url: hosts/seoskills-sh-hosts.yml
- group: other
  href: https://artifacts.apis.io/seoskills-sh/vendors/seoskills-sh-vendors.yml
  title: ''
  type: Vendors
  url: vendors/seoskills-sh-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://seoskills.sh/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://seoskills.sh/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://seoskills.sh/every-app/open-seo/seo-project-setup
- group: auth
  href: https://artifacts.apis.io/seoskills-sh/security/seoskills-sh-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/seoskills-sh-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/seoskills-sh/security/seoskills-sh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seoskills-sh-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://seoskills.sh/
- group: docs
  title: ''
  type: Documentation
  url: https://seoskills.sh/docs
- group: operate
  title: ''
  type: Support
  url: https://seoskills.sh/contact
coverage:
  detail: Documentation is HTML pages without machine‑readable OpenAPI/AsyncAPI specs.
  evidence:
  - status: 200
    url: https://seoskills.sh/docs
  - status: 200
    url: https://seoskills.sh/api/skills
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-24'
description: seoskills.sh is a directory and package manager for SEO agent skills. It allows installation of SEO capabilities into AI agents like Claude and ChatGPT, providing a searchable catalog of skills backed by GitHub repositories. The platform offers documentation, quick start guides, and contact support, aiming to enhance SEO automation across various tools and services.
image: https://seoskills.sh/opengraph-image?0f439c7e9b7475ab
layout: provider
modified: '2026-11-24'
name: seoskills.sh
nav: Providers
network: true
overview: 'seoskills.sh is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, SEO, Directory, Package Manager, and Artificial Intelligence.


  seoskills.sh''s developer surface includes CLI, getting-started guide, documentation, support, and 10 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 18.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.12
      facet: regulatory
      mean: 15.1
      score: 15.9
      weight: 0.15
    base: 18.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.43
  coverage:
    artifact_dirs: 8
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 83.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: seoskills.sh Domain Security
  slug: seoskills-sh-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: seoskills.sh Vulnerability Disclosure
  slug: seoskills-sh-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: seoskills-sh
tags:
- Company
- SEO
- Directory
- Package Manager
- Artificial Intelligence
- Tools
website: https://seoskills.sh/
---
