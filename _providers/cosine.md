---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    agent_skills: documented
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Cosine provides a developer API documented at https://cosine.sh/docs/reference/.
  name: Cosine API
  slug: cosine-api-2
- baseURL: https://cosine.sh
  baseurl_source: declared
  description: Cosine API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-15); not the provider's own document.
  name: Cosine API
  slug: cosine-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/cosine/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/cosine/plans/cosine-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cosine-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cosine/rules/cosine-rules.yml
  title: ''
  type: Spectral
  url: rules/cosine-rules.yml
- group: design
  href: https://artifacts.apis.io/cosine/vocabulary/cosine-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cosine-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/cosine/cli/cosine-cli.yml
  title: ''
  type: CLI
  url: cli/cosine-cli.yml
- group: operate
  href: https://artifacts.apis.io/cosine/changelog/cosine-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cosine-changelog.yml
- group: design
  href: https://artifacts.apis.io/cosine/conformance/cosine-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cosine-conformance.yml
- group: other
  href: https://artifacts.apis.io/cosine/hosts/cosine-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cosine-hosts.yml
- group: other
  href: https://artifacts.apis.io/cosine/vendors/cosine-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cosine-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://cosine.sh/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://cosine.sh/newsroom
- group: start
  title: ''
  type: Login
  url: https://cosine.sh/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.cosine.sh/
- group: operate
  title: ''
  type: ChangeLog
  url: https://cosine.sh/docs/cli/changelog
- group: auth
  href: https://artifacts.apis.io/cosine/security/cosine-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cosine-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cosine.sh
- group: docs
  title: ''
  type: Documentation
  url: https://cosine.sh/docs
- group: docs
  title: ''
  type: APIReference
  url: https://cosine.sh/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://cosine.sh/docs#get-started
- group: company
  title: ''
  type: Blog
  url: https://cosine.sh/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cosine.sh/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cosine.sh/legal/privacy
coverage:
  checked: '2026-12-15'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://cosine.sh/docs/reference/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-14'
description: Cosine builds sovereign AI solutions for regulated environments, offering air‑gapped hardware, cloud and desktop deployments. Their Lumen Sovereign models run on the UK’s largest supercomputer, targeting critical industries with strict data control and compliance.
image: https://images.prismic.io/cosine/yFUTgyKov7Q7TYyK_CosineHomepage-MetaImage.png?auto=compress&rect=0%2C68%2C3600%2C1890&w=1200&h=630&fit=crop&fm=jpg&q=85
layout: provider
modified: '2026-12-14'
name: Cosine
nav: Providers
network: true
overview: 'Cosine is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Sovereign AI, Regulated Industries, Air‑gapped Deployment, Managed Cloud, and Defence.


  The Cosine catalog on APIs.io includes 1 Spectral governance ruleset.


  Cosine''s developer surface includes CLI, changelog, pricing, documentation, API reference, getting-started guide, engineering blog, and 15 more developer resources.'
plans:
- name: Cosine Plans Pricing
  plan_count: 8
  slug: cosine-plans-pricing
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 66
  extends:
  - spectral:oas
  name: Cosine API Rules
  rule_count: 25
  severity_counts:
    error: 23
    hint: 0
    info: 1
    warn: 1
  slug: cosine-rules
score:
  band: thin
  composite: 39.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.43
      facet: regulatory
      mean: 13.3
      score: 16.2
      weight: 0.15
    base: 38.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.14
  coverage:
    artifact_dirs: 17
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 13.3
    developer_ergonomics: 55.1
    discoverability: 58.9
    operational_transparency: 14.3
  previous_composite: 39.1
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 16.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Cosine Domain Security
  slug: cosine-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: cosine
tags:
- Sovereign AI
- Regulated Industries
- Air‑gapped Deployment
- Managed Cloud
- Defence
- Government
- Financial Services
- Software Engineering
website: https://cosine.sh
---
