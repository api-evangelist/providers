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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: documented
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 48.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 37
  human_in_the_loop: 1
  name: Mida Agentic Access
  operation_count: 72
  slug: mida-so-agentic-access
  summary_line: 72 operations · 37 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api-us.mida.so
  baseurl_source: declared
  description: The Account API from Mida — 2 operation(s) for account.
  name: Mida Account API
  slug: mida-so-account-api
- baseURL: https://api-us.mida.so
  baseurl_source: declared
  description: The Events API from Mida — 3 operation(s) for events.
  name: Mida Events API
  slug: mida-so-events-api
- baseURL: https://api-us.mida.so
  baseurl_source: declared
  description: The Exclusion groups API from Mida — 2 operation(s) for exclusion groups.
  name: Mida Exclusion groups API
  slug: mida-so-exclusion-groups-api
- baseURL: https://api-us.mida.so
  baseurl_source: declared
  description: The Experiments API from Mida — 17 operation(s) for experiments.
  name: Mida Experiments API
  slug: mida-so-experiments-api
- baseURL: https://api-us.mida.so
  baseurl_source: declared
  description: The Goals API from Mida — 3 operation(s) for goals.
  name: Mida Goals API
  slug: mida-so-goals-api
- baseURL: https://api-us.mida.so
  baseurl_source: declared
  description: The Hypotheses API from Mida — 2 operation(s) for hypotheses.
  name: Mida Hypotheses API
  slug: mida-so-hypotheses-api
- baseURL: https://api-us.mida.so
  baseurl_source: declared
  description: The Personalization API from Mida — 5 operation(s) for personalization.
  name: Mida Personalization API
  slug: mida-so-personalization-api
- baseURL: https://api-us.mida.so
  baseurl_source: declared
  description: The Projects API from Mida — 11 operation(s) for projects.
  name: Mida Projects API
  slug: mida-so-projects-api
- baseURL: https://api-us.mida.so
  baseurl_source: declared
  description: The Surveys API from Mida — 6 operation(s) for surveys.
  name: Mida Surveys API
  slug: mida-so-surveys-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/mida-so/capabilities/mida-so-capability-edges.yml
  title: Mida Business Capability Map
  type: CapabilityMap
  url: capabilities/mida-so-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/mida-so/agentic-access/mida-so-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mida-so-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/mida-so/plans/mida-so-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mida-so-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mida-so/rules/mida-so-rules.yml
  title: ''
  type: Spectral
  url: rules/mida-so-rules.yml
- group: design
  href: https://artifacts.apis.io/mida-so/vocabulary/mida-so-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mida-so-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mida-so/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mida-so/conventions/mida-so-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/mida-so-conventions.yml
- group: design
  href: https://artifacts.apis.io/mida-so/conventions/mida-so-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mida-so-conventions.yml
- group: auth
  href: https://artifacts.apis.io/mida-so/authentication/mida-so-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mida-so-authentication.yml
- group: design
  href: https://artifacts.apis.io/mida-so/errors/mida-so-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mida-so-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mida-so/conformance/mida-so-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mida-so-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mida-so/llms/mida-so-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mida-so-llms.txt
- group: auth
  href: https://artifacts.apis.io/mida-so/well-known/mida-so-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mida-so-help-security.txt
- group: agent
  href: https://artifacts.apis.io/mida-so/well-known/mida-so-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mida-so-well-known.yml
- group: other
  href: https://artifacts.apis.io/mida-so/hosts/mida-so-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mida-so-hosts.yml
- group: other
  href: https://artifacts.apis.io/mida-so/vendors/mida-so-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mida-so-vendors.yml
- group: build
  href: https://artifacts.apis.io/mida-so/packages/mida-so-packages.yml
  title: ''
  type: SDKs
  url: packages/mida-so-packages.yml
- group: build
  href: https://artifacts.apis.io/mida-so/packages/mida-so-packages.yml
  title: ''
  type: Packages
  url: packages/mida-so-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://www.mida.so/integration/webhook
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mida.so/terms
- group: operate
  title: ''
  type: Support
  url: https://help.mida.so/en/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.mida.so/
- group: operate
  title: ''
  type: Roadmap
  url: https://www.mida.so/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mida.so/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.mida.so/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.mida.so/press
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mida-so
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.mida.so/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.mida.so/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.mida.so/docs/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mida.so/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.mida.so
- group: docs
  title: ''
  type: APIReference
  url: https://docs.mida.so/docs/intro
- group: auth
  href: https://artifacts.apis.io/mida-so/security/mida-so-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mida-so-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mida.so/
created: '2026-11-18'
description: Mida is a lightweight AI‑powered A/B testing platform for websites. It enables running experiments, personalizing pages, and measuring conversions without developers. The free plan includes 100K monthly tracked users, and the service focuses on simplicity and speed for marketers and product teams.
image: https://www.mida.so/og/index.png
layout: provider
modified: '2026-11-18'
name: Mida
nav: Providers
network: true
overview: 'Mida publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Account API, Events API, Exclusion groups API, and 6 more. Tagged areas include A/B Testing, Artificial Intelligence, Marketing, Analytics, and Software-as-a-Service.


  The Mida catalog on APIs.io includes 1 Spectral governance ruleset.


  Mida''s developer surface includes authentication, support, pricing, changelog, engineering blog, getting-started guide, documentation, and 28 more developer resources.'
plans:
- name: Mida Plans Pricing
  plan_count: 3
  slug: mida-so-plans-pricing
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Mida API Rules
  rule_count: 59
  severity_counts:
    error: 53
    hint: 0
    info: 2
    warn: 4
  slug: mida-so-rules
score:
  band: strong
  composite: 57.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.36
  coverage:
    artifact_dirs: 23
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 54.8
    developer_ergonomics: 64.5
    discoverability: 85.7
    operational_transparency: 54.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Mida Authentication
  slug: mida-so-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Mida Domain Security
  slug: mida-so-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 5
skills:
- name: mida-so-create-and-launch-experiment
  slug: mida-so-create-and-launch-experiment
  url: https://artifacts.apis.io/mida-so/skills/mida-so-create-and-launch-experiment.md
- name: mida-so-create-project
  slug: mida-so-create-project
  url: https://artifacts.apis.io/mida-so/skills/mida-so-create-project.md
- name: mida-so-manage-events
  slug: mida-so-manage-events
  url: https://artifacts.apis.io/mida-so/skills/mida-so-manage-events.md
- name: mida-so-manage-goals
  slug: mida-so-manage-goals
  url: https://artifacts.apis.io/mida-so/skills/mida-so-manage-goals.md
- name: mida-so-personalization-campaign-setup
  slug: mida-so-personalization-campaign-setup
  url: https://artifacts.apis.io/mida-so/skills/mida-so-personalization-campaign-setup.md
slug: mida-so
tags:
- A/B Testing
- Artificial Intelligence
- Marketing
- Analytics
- Software-as-a-Service
- Platform
website: https://mida.so/
---
