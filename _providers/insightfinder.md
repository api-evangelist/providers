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
  score: 17.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: InsightFinder API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-04); not the provider's own document.
  name: InsightFinder API
  slug: insightfinder-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/insightfinder/plans/insightfinder-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/insightfinder-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/insightfinder/rules/insightfinder-rules.yml
  title: ''
  type: Spectral
  url: rules/insightfinder-rules.yml
- group: design
  href: https://artifacts.apis.io/insightfinder/vocabulary/insightfinder-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/insightfinder-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/insightfinder/changelog/insightfinder-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/insightfinder-changelog.yml
- group: design
  href: https://artifacts.apis.io/insightfinder/conformance/insightfinder-conformance.yml
  title: ''
  type: Conformance
  url: conformance/insightfinder-conformance.yml
- group: agent
  href: https://artifacts.apis.io/insightfinder/llms/insightfinder-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/insightfinder-llms.txt
- group: other
  href: https://artifacts.apis.io/insightfinder/hosts/insightfinder-hosts.yml
  title: ''
  type: Hosts
  url: hosts/insightfinder-hosts.yml
- group: other
  href: https://artifacts.apis.io/insightfinder/vendors/insightfinder-vendors.yml
  title: ''
  type: Vendors
  url: vendors/insightfinder-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://insightfinder.com/terms-of-use/
- group: auth
  title: ''
  type: Security
  url: https://insightfinder.com/company/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://insightfinder.com/privacy-policy/
- group: other
  title: ''
  type: Leadership
  url: https://insightfinder.com/company/team/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/insightfinder
- group: company
  title: ''
  type: Blog
  url: https://insightfinder.com/blog/
- group: auth
  href: https://artifacts.apis.io/insightfinder/security/insightfinder-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/insightfinder-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://insightfinder.com/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/insightfinder/ari-action-agent
coverage:
  checked: '2026-12-04'
  detail: The provider's documentation pages (e.g., https://insightfinder.com/products/aio-docs/) contain API information but no machine‑readable OpenAPI, AsyncAPI, GraphQL, or other contract.
  evidence:
  - status: 200
    url: https://insightfinder.com/products/aio-docs/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-04'
description: InsightFinder provides an AI-driven platform for site reliability engineering (SRE) and proactive reliability monitoring. It offers real‑time anomaly detection, automated root‑cause analysis, and predictive insights to help enterprises maintain high availability and performance of their applications and infrastructure. The service integrates with popular monitoring tools, cloud providers, and incident management systems, delivering actionable recommendations and automated remediation suggestions to reduce downtime and operational overhead.
image: https://insightfinder.com/wp-content/uploads/2020/05/InsightFinder-Logo.jpg
layout: provider
modified: '2026-12-04'
name: InsightFinder
nav: Providers
network: true
overview: 'InsightFinder is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, SRE, Monitoring, Anomaly Detection, and Reliability.


  The InsightFinder catalog on APIs.io includes 1 Spectral governance ruleset.


  InsightFinder''s developer surface includes changelog, engineering blog, and 15 more developer resources.'
plans:
- name: InsightFinder Plans Pricing
  plan_count: 3
  slug: insightfinder-plans-pricing
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 68
  extends:
  - spectral:oas
  name: InsightFinder API Rules
  rule_count: 27
  severity_counts:
    error: 25
    hint: 0
    info: 1
    warn: 1
  slug: insightfinder-rules
score:
  band: thin
  composite: 26.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 25.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.38
  coverage:
    artifact_dirs: 17
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 8.6
    discoverability: 66.1
    operational_transparency: 28.6
  previous_composite: 26.4
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/insightfinder/insightfinder-2026-12-08T220726.png
security:
- kind: domain-security
  name: InsightFinder Domain Security
  slug: insightfinder-domain-security
  summary_line: TLSv1.3 · DMARC
slug: insightfinder
tags:
- Artificial Intelligence
- SRE
- Monitoring
- Anomaly Detection
- Reliability
website: https://insightfinder.com/
---
