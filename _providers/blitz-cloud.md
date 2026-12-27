---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Blitz Cloud platform
  name: Blitz Cloud API
  slug: blitz-cloud-api-2
- description: 'BlitzWorks API as documented publicly: 5 operations. Contract generated from the documentation by API Evangelist (2026-11-02); not the provider''s own document.'
  name: BlitzWorks API
  slug: blitz-cloud-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/blitz-cloud/plans/blitz-cloud-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/blitz-cloud-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/blitz-cloud/rules/blitz-cloud-rules.yml
  title: ''
  type: Spectral
  url: rules/blitz-cloud-rules.yml
- group: design
  href: https://artifacts.apis.io/blitz-cloud/vocabulary/blitz-cloud-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/blitz-cloud-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/blitz-cloud/cli/blitz-cloud-cli.yml
  title: ''
  type: CLI
  url: cli/blitz-cloud-cli.yml
- group: operate
  href: https://artifacts.apis.io/blitz-cloud/changelog/blitz-cloud-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/blitz-cloud-changelog.yml
- group: design
  href: https://artifacts.apis.io/blitz-cloud/conformance/blitz-cloud-conformance.yml
  title: ''
  type: Conformance
  url: conformance/blitz-cloud-conformance.yml
- group: agent
  href: https://artifacts.apis.io/blitz-cloud/llms/blitz-cloud-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/blitz-cloud-llms.txt
- group: other
  href: https://artifacts.apis.io/blitz-cloud/hosts/blitz-cloud-hosts.yml
  title: ''
  type: Hosts
  url: hosts/blitz-cloud-hosts.yml
- group: other
  href: https://artifacts.apis.io/blitz-cloud/vendors/blitz-cloud-vendors.yml
  title: ''
  type: Vendors
  url: vendors/blitz-cloud-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://blitz.cloud/terms/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.blitz.cloud/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://blitz.cloud/privacy/
- group: docs
  title: ''
  type: Documentation
  url: https://blitz.cloud/docs/
- group: operate
  title: ''
  type: ChangeLog
  url: https://blitz.cloud/changelog/
- group: company
  title: ''
  type: Blog
  url: https://blitz.cloud/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://blitz.cloud/pricing/
- group: start
  title: ''
  type: GettingStarted
  url: https://blitz.cloud/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/blitz-cloud/security/blitz-cloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blitz-cloud-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://blitz.cloud/
- group: commercial
  href: https://artifacts.apis.io/blitz-cloud/terms/blitz-cloud-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/blitz-cloud-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/blitz-cloud/privacy/blitz-cloud-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/blitz-cloud-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/blitz-cloud/eligibility/blitz-cloud-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/blitz-cloud-eligibility.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/blitzworks-io/blitz-cloud-mcp
coverage:
  checked: '2026-11-02'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found at the API host.
  evidence:
  - status: 404
    url: https://api.blitz.cloud/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-02'
description: Deploy your app, API or bot from GitHub and keep it online around the clock in the EU, with nightly backups. Try it free, Pro from 7 EUR a month. blitz.cloud puts apps online under an address that belongs to you, offering EU servers, backups, and AI integration.
image: https://blitz.cloud/og.png
layout: provider
modified: '2026-11-02'
name: BlitzWorks
nav: Providers
network: true
overview: 'BlitzWorks is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Hosting, EU, Application, Bots, and Artificial Intelligence.


  The BlitzWorks catalog on APIs.io includes 1 Spectral governance ruleset.


  BlitzWorks'' developer surface includes CLI, changelog, documentation, engineering blog, pricing, getting-started guide, and 17 more developer resources.'
plans:
- name: BlitzWorks Plans Pricing
  plan_count: 3
  slug: blitz-cloud-plans-pricing
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 63
  extends:
  - spectral:oas
  name: BlitzWorks API Rules
  rule_count: 22
  severity_counts:
    error: 20
    hint: 0
    info: 1
    warn: 1
  slug: blitz-cloud-rules
score:
  band: thin
  composite: 37.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.03
      facet: regulatory
      mean: 15.1
      score: 15.3
      weight: 0.15
    base: 37.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.23
  coverage:
    artifact_dirs: 22
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 10.7
    developer_ergonomics: 38.8
    discoverability: 64.3
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.2
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: BlitzWorks Domain Security
  slug: blitz-cloud-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: blitz-cloud
tags:
- Hosting
- EU
- Application
- Bots
- Artificial Intelligence
- Company
website: https://blitz.cloud/
---
