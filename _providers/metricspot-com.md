---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: MetricSpot Agentic Access
  operation_count: 12
  slug: metricspot-com-agentic-access
  summary_line: 12 operations · 5 acting
api_count: 1
apis:
- baseURL: https://app.metricspot.com
  baseurl_source: declared
  description: Create, list, fetch, and manage SEO audits.
  name: MetricSpot Audits API
  slug: metricspot-com-audits-api
- baseURL: https://app.metricspot.com
  baseurl_source: declared
  description: Generate, poll, and download white-label PDF reports.
  name: MetricSpot Pdfs API
  slug: metricspot-com-pdfs-api
- baseURL: https://app.metricspot.com
  baseurl_source: declared
  description: Anonymous endpoints with IP-based rate limits. No auth.
  name: MetricSpot Public API
  slug: metricspot-com-public-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/metricspot-com/capabilities/metricspot-com-capability-edges.yml
  title: MetricSpot Business Capability Map
  type: CapabilityMap
  url: capabilities/metricspot-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/metricspot-com/agentic-access/metricspot-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/metricspot-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/metricspot-com/plans/metricspot-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/metricspot-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/metricspot-com/rules/metricspot-com-rules.yml
  title: ''
  type: Spectral
  url: rules/metricspot-com-rules.yml
- group: design
  href: https://artifacts.apis.io/metricspot-com/json-ld/metricspot-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/metricspot-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/metricspot-com/vocabulary/metricspot-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/metricspot-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/metricspot-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/metricspot-com/data-model/metricspot-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/metricspot-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/metricspot-com/authentication/metricspot-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/metricspot-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/metricspot-com/errors/metricspot-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/metricspot-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/metricspot-com/conformance/metricspot-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/metricspot-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/metricspot-com/llms/metricspot-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/metricspot-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/metricspot-com/well-known/metricspot-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/metricspot-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/metricspot-com/hosts/metricspot-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/metricspot-com-hosts.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://metricspot.com/changelog/
- group: start
  title: ''
  type: GettingStarted
  url: https://metricspot.com/docs/mcp-quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://metricspot.com/features/seo-api/reference/
- group: auth
  href: https://artifacts.apis.io/metricspot-com/security/metricspot-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/metricspot-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://metricspot.com/
- group: docs
  title: ''
  type: Documentation
  url: https://metricspot.com/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://metricspot.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://metricspot.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://metricspot.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://metricspot.com/privacy/
created: '2026-11-18'
description: MetricSpot provides SEO and AI‑readability audit services, offering white‑label PDF reports for agencies and freelancers. The platform evaluates websites across ten lenses, including technical SEO, content quality, accessibility, and AI‑readability, delivering results in seconds. It also features tools for white‑label SEO, AI search visibility, competitor comparison, and integrations with Google Analytics 4 and Search Console.
image: https://metricspot.com/og/en/index.png
json_schemas:
- name: AnonymousAuditResponse
  property_count: 2
  slug: metricspot-com-anonymous-audit-response
- name: AuditDetail
  property_count: 4
  slug: metricspot-com-audit-detail
- name: AuditQueued
  property_count: 6
  slug: metricspot-com-audit-queued
- name: AuditSummary
  property_count: 10
  slug: metricspot-com-audit-summary
- name: PdfStatus
  property_count: 7
  slug: metricspot-com-pdf-status
- name: UsageSnapshot
  property_count: 6
  slug: metricspot-com-usage-snapshot
jsonld:
- class_count: 20
  name: Metricspot Com Context
  property_count: 43
  slug: metricspot-com-context
layout: provider
modified: '2026-11-18'
name: MetricSpot
nav: Providers
network: true
overview: 'MetricSpot publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Audits API, Pdfs API, and Public API. Tagged areas include SEO, AI‑readability, Digital marketing agencies, Freelancers, and In‑house teams.


  The MetricSpot catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  MetricSpot''s developer surface includes authentication, changelog, getting-started guide, API reference, documentation, pricing, engineering blog, and 17 more developer resources.'
plans:
- name: MetricSpot Plans Pricing
  plan_count: 3
  slug: metricspot-com-plans-pricing
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: MetricSpot API Rules
  rule_count: 67
  severity_counts:
    error: 63
    hint: 0
    info: 3
    warn: 1
  slug: metricspot-com-rules
score:
  band: developing
  composite: 51.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.03
  coverage:
    artifact_dirs: 25
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 77.5
    developer_ergonomics: 48.1
    discoverability: 73.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/metricspot-com/metricspot-com-2026-12-08T231010.png
security:
- kind: authentication
  name: MetricSpot Authentication
  slug: metricspot-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: MetricSpot Domain Security
  slug: metricspot-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: audit
  slug: metricspot-com-audit-skill
  url: https://artifacts.apis.io/metricspot-com/skills/metricspot-com-audit-skill.md
slug: metricspot-com
tags:
- SEO
- AI‑readability
- Digital marketing agencies
- Freelancers
- In‑house teams
- Resellers
- Audit tool
website: https://metricspot.com/
---
