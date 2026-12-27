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
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: Curvenote Agentic Access
  operation_count: 34
  slug: curvenote-agentic-access
  summary_line: 34 operations · 15 acting
api_count: 2
apis:
- baseURL: https://api.curvenote.com
  baseurl_source: declared
  description: The Blocks API from Curvenote, for blocks.
  name: Curvenote Blocks API
  slug: curvenote-blocks-api
- baseURL: https://api.curvenote.com
  baseurl_source: declared
  description: The Comments API from Curvenote, for comments.
  name: Curvenote Comments API
  slug: curvenote-comments-api
- baseURL: https://api.curvenote.com
  baseurl_source: declared
  description: The Drafts API from Curvenote, for drafts.
  name: Curvenote Drafts API
  slug: curvenote-drafts-api
- baseURL: https://api.curvenote.com
  baseurl_source: declared
  description: The Project Access API from Curvenote, for project access.
  name: Curvenote Project Access API
  slug: curvenote-project-access-api
- baseURL: https://api.curvenote.com
  baseurl_source: declared
  description: The Projects API from Curvenote, for projects.
  name: Curvenote Projects API
  slug: curvenote-projects-api
- baseURL: https://api.curvenote.com
  baseurl_source: declared
  description: The Users API from Curvenote, for users.
  name: Curvenote Users API
  slug: curvenote-users-api
- baseURL: https://api.curvenote.com
  baseurl_source: declared
  description: The Versions API from Curvenote, for versions.
  name: Curvenote Versions API
  slug: curvenote-versions-api
artifact_total: 16
common:
- group: agent
  href: https://artifacts.apis.io/curvenote/agentic-access/curvenote-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/curvenote-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/curvenote/plans/curvenote-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/curvenote-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/curvenote/rules/curvenote-rules.yml
  title: ''
  type: Spectral
  url: rules/curvenote-rules.yml
- group: design
  href: https://artifacts.apis.io/curvenote/vocabulary/curvenote-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/curvenote-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/curvenote/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/curvenote/cli/curvenote-cli.yml
  title: ''
  type: CLI
  url: cli/curvenote-cli.yml
- group: operate
  href: https://artifacts.apis.io/curvenote/changelog/curvenote-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/curvenote-changelog.yml
- group: design
  href: https://artifacts.apis.io/curvenote/conventions/curvenote-conventions.yml
  title: ''
  type: Conventions
  url: conventions/curvenote-conventions.yml
- group: design
  href: https://artifacts.apis.io/curvenote/lifecycle/curvenote-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/curvenote-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/curvenote/errors/curvenote-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/curvenote-problem-types.yml
- group: design
  href: https://artifacts.apis.io/curvenote/conformance/curvenote-conformance.yml
  title: ''
  type: Conformance
  url: conformance/curvenote-conformance.yml
- group: other
  href: https://artifacts.apis.io/curvenote/overlays/curvenote-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/curvenote-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/curvenote/llms/curvenote-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/curvenote-llms.txt
- group: other
  href: https://artifacts.apis.io/curvenote/hosts/curvenote-hosts.yml
  title: ''
  type: Hosts
  url: hosts/curvenote-hosts.yml
- group: build
  href: https://artifacts.apis.io/curvenote/integrations/curvenote-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/curvenote-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/curvenote/vendors/curvenote-vendors.yml
  title: ''
  type: Vendors
  url: vendors/curvenote-vendors.yml
- group: build
  href: https://artifacts.apis.io/curvenote/packages/curvenote-packages.yml
  title: ''
  type: SDKs
  url: packages/curvenote-packages.yml
- group: build
  href: https://artifacts.apis.io/curvenote/packages/curvenote-packages.yml
  title: ''
  type: Packages
  url: packages/curvenote-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://curvenote.com/docs/studio/get-started/quickstart
- group: auth
  href: https://artifacts.apis.io/curvenote/authentication/curvenote-authentication.yml
  title: ''
  type: Authentication
  url: authentication/curvenote-authentication.yml
- group: auth
  href: https://artifacts.apis.io/curvenote/security/curvenote-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/curvenote-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://curvenote.com
- group: company
  title: ''
  type: About
  url: https://curvenote.com/about
- group: docs
  title: ''
  type: Documentation
  url: https://curvenote.com/docs
- group: build
  title: ''
  type: CLI
  url: https://curvenote.com/docs/cli
- group: company
  title: ''
  type: Blog
  url: https://curvenote.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://curvenote.com/changelog
- group: company
  title: ''
  type: Newsroom
  url: https://curvenote.com/news
- group: commercial
  title: ''
  type: Pricing
  url: https://curvenote.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://curvenote.com/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://curvenote.com/legal
- group: start
  title: ''
  type: SignUp
  url: https://curvenote.com/signup
- group: start
  title: ''
  type: Login
  url: https://editor.curvenote.com
- group: operate
  title: ''
  type: Support
  url: https://curvenote.com/contact
- group: build
  title: ''
  type: Integrations
  url: https://curvenote.com/integrations
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/curvenote
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/curvenote
- group: company
  title: ''
  type: Bluesky
  url: https://bsky.app/profile/curvenote.com
- group: operate
  title: ''
  type: Slack
  url: https://slack.curvenote.dev/
created: '2026-12-14'
description: Curvenote is a scientific content management system (SCMS) for research teams, publishers, institutions and funders whose work lives in data, code and figures. Founded in 2019 and backed by Y Combinator, it turns reports, figures and results into versioned building blocks connected to the evidence behind them, with a collaborative Editor, a Reader, a CLI, and publishing infrastructure for journals, preprint repositories, science hubs and interactive articles.
image: https://cdn.sanity.io/images/6molblxe/draft/35f66f6bfd20a7081bf0f244404dad4e3f8f2da0-1200x630.png?w=1200&h=630&fit=crop&auto=format
layout: provider
modified: '2026-12-14'
name: Curvenote
nav: Providers
network: true
overview: 'Curvenote publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Blocks API, Comments API, Drafts API, and 4 more. Tagged areas include Company, Scholarly Publishing, Research, Content Management, and Open Science.


  The Curvenote catalog on APIs.io includes 1 Spectral governance ruleset.


  Curvenote''s developer surface includes CLI, changelog, getting-started guide, authentication, documentation, engineering blog, pricing, and 32 more developer resources.'
plans:
- name: Curvenote Plans Pricing
  plan_count: 1
  slug: curvenote-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 0
  name: Curvenote Rate Limits
  slug: curvenote-rate-limits
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Curvenote API Rules
  rule_count: 38
  severity_counts:
    error: 35
    hint: 0
    info: 2
    warn: 1
  slug: curvenote-rules
score:
  band: developing
  composite: 47.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.41
      facet: regulatory
      mean: 18.4
      score: 27.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.08
  coverage:
    artifact_dirs: 26
    catalog_earned: 50.8
    catalog_earned_first_party: 8.0
    catalog_gap: 64.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 2.8
  facets:
    access_clarity: 44.7
    contract_governance: 35.6
    contract_quality: 43.0
    developer_ergonomics: 62.2
    discoverability: 75.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 27.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Curvenote Authentication
  slug: curvenote-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Curvenote Domain Security
  slug: curvenote-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: curvenote-edit-block-via-draft
  slug: curvenote-edit-block-via-draft
  url: https://artifacts.apis.io/curvenote/skills/curvenote-edit-block-via-draft.md
- name: curvenote-review-block-comments
  slug: curvenote-review-block-comments
  url: https://artifacts.apis.io/curvenote/skills/curvenote-review-block-comments.md
- name: curvenote-share-project
  slug: curvenote-share-project
  url: https://artifacts.apis.io/curvenote/skills/curvenote-share-project.md
slug: curvenote
tags:
- Company
- Scholarly Publishing
- Research
- Content Management
- Open Science
- Publishing Infrastructure
- Collaboration
website: https://curvenote.com
---
