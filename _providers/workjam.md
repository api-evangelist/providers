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
  band: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 55.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: WorkJam Agentic Access
  operation_count: 5
  slug: workjam-agentic-access
  summary_line: 5 operations
api_count: 1
apis:
- baseURL: https://www.workjam.com/wp-json
  baseurl_source: declared
  description: Public, read-only WordPress REST API behind www.workjam.com, published by WorkJam as an OpenAPI 3.0.3 document at https://www.workjam.com/openapi.json (info.title "WorkJam", servers[] https://www.work
  name: WorkJam Website Content API
  slug: workjam-website-content-api
artifact_total: 10
common:
- group: agent
  href: https://artifacts.apis.io/workjam/agentic-access/workjam-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/workjam-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/workjam/plans/workjam-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/workjam-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/workjam/rules/workjam-rules.yml
  title: ''
  type: Spectral
  url: rules/workjam-rules.yml
- group: design
  href: https://artifacts.apis.io/workjam/json-ld/workjam-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/workjam-context.jsonld
- group: design
  href: https://artifacts.apis.io/workjam/vocabulary/workjam-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/workjam-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/workjam/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/workjam/data-model/workjam-data-model.yml
  title: ''
  type: DataModel
  url: data-model/workjam-data-model.yml
- group: design
  href: https://artifacts.apis.io/workjam/conventions/workjam-conventions.yml
  title: ''
  type: Conventions
  url: conventions/workjam-conventions.yml
- group: design
  href: https://artifacts.apis.io/workjam/lifecycle/workjam-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/workjam-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/workjam/errors/workjam-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/workjam-problem-types.yml
- group: design
  href: https://artifacts.apis.io/workjam/conformance/workjam-conformance.yml
  title: ''
  type: Conformance
  url: conformance/workjam-conformance.yml
- group: other
  href: https://artifacts.apis.io/workjam/overlays/workjam-website-content-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/workjam-website-content-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/workjam/llms/workjam-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/workjam-llms.txt
- group: other
  href: https://artifacts.apis.io/workjam/a2a/workjam-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/workjam-a2a.yml
- group: auth
  href: https://artifacts.apis.io/workjam/well-known/workjam-statusnow-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/workjam-statusnow-security.txt
- group: auth
  href: https://artifacts.apis.io/workjam/well-known/workjam-customer-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/workjam-customer-security.txt
- group: agent
  href: https://artifacts.apis.io/workjam/well-known/workjam-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/workjam-well-known.yml
- group: other
  href: https://artifacts.apis.io/workjam/hosts/workjam-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/workjam-hosts.yml
- group: build
  href: https://artifacts.apis.io/workjam/integrations/workjam-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/workjam-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/workjam/vendors/workjam-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/workjam-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.workjam.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.workjam.com/newsroom/
- group: other
  title: ''
  type: Leadership
  url: https://www.workjam.com/leadership/
- group: auth
  href: https://artifacts.apis.io/workjam/security/workjam-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/workjam-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.workjam.com/
- group: operate
  title: ''
  type: Support
  url: https://customer.support.workjam.com/servicedesk/customer/portals
- group: company
  title: ''
  type: Blog
  url: https://www.workjam.com/digital-workplace-blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.workjam.com/frontline-connect-pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.workjam.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.workjam.com/privacy-policy/
- group: commercial
  title: ''
  type: Legal
  url: https://www.workjam.com/company/legal/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trustreport.workjam.com/
- group: build
  title: ''
  type: Integrations
  url: https://www.workjam.com/partners/?type=technology
- group: company
  title: ''
  type: LinkedIn
  url: https://ca.linkedin.com/company/workjam
created: '2026-12-25'
description: WorkJam is a frontline operations platform for enterprise retailers, grocers, hospitality, healthcare and manufacturing employers. Its AI-powered digital workplace app combines employee communications, task management, audits, learning and knowledge management, flexible shift management that extends existing workforce management (WFM) systems, and earned wage access. It integrates with technology partners such as UKG, ADP, Legion, DailyPay, Google and Microsoft, and offers Frontline Connect for small and mid-size businesses.
image: https://www.workjam.com/wp-content/uploads/2026/01/WorkJam_Logo_RGB-1.png
json_schemas:
- name: Content
  property_count: 8
  slug: workjam-content
- name: SearchResult
  property_count: 5
  slug: workjam-search-result
jsonld:
- class_count: 4
  name: Workjam Context
  property_count: 14
  slug: workjam-context
layout: provider
modified: '2026-12-25'
name: WorkJam
nav: Providers
network: true
overview: 'WorkJam publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Website Content API. Tagged areas include Company, Frontline Workforce, Employee Communications, Task Management, and Workforce Management.


  The WorkJam catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  WorkJam''s developer surface includes support, engineering blog, pricing, legal docs, and 30 more developer resources.'
plans:
- name: WorkJam Plans Pricing
  plan_count: 4
  slug: workjam-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 0
  name: WorkJam Rate Limits
  slug: workjam-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: WorkJam API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: workjam-rules
score:
  band: thin
  composite: 37.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    base: 35.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.82
  coverage:
    artifact_dirs: 27
    catalog_earned: 71.8
    catalog_earned_first_party: 12.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 57.4
    contract_governance: 35.6
    contract_quality: 25.0
    developer_ergonomics: 8.7
    discoverability: 87.5
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: WorkJam Domain Security
  slug: workjam-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: find-workjam-website-content
  slug: workjam-find-website-content
  url: https://artifacts.apis.io/workjam/skills/workjam-find-website-content.md
slug: workjam
tags:
- Company
- Frontline Workforce
- Employee Communications
- Task Management
- Workforce Management
- Shift Scheduling
- Employee Engagement
- Retail
website: https://www.workjam.com/
---
