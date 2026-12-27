---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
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
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 37.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 36
  human_in_the_loop: 1
  name: Tedix Agentic Access
  operation_count: 77
  slug: tedix-dev-agentic-access
  summary_line: 77 operations · 36 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.tedix.dev/v1
  baseurl_source: declared
  description: The app-adapters API from Tedix — 3 operation(s) for app-adapters.
  name: Tedix App Adapters API
  slug: tedix-dev-app-adapters-api
- baseURL: https://api.tedix.dev/v1
  baseurl_source: declared
  description: The app-tools API from Tedix — 4 operation(s) for app-tools.
  name: Tedix App Tools API
  slug: tedix-dev-app-tools-api
- baseURL: https://api.tedix.dev/v1
  baseurl_source: declared
  description: The apps API from Tedix — 4 operation(s) for apps.
  name: Tedix Apps API
  slug: tedix-dev-apps-api
- baseURL: https://api.tedix.dev/v1
  baseurl_source: declared
  description: The audit API from Tedix — 3 operation(s) for audit.
  name: Tedix Audit API
  slug: tedix-dev-audit-api
- baseURL: https://api.tedix.dev/v1
  baseurl_source: declared
  description: The billing API from Tedix — 6 operation(s) for billing.
  name: Tedix Billing API
  slug: tedix-dev-billing-api
- baseURL: https://api.tedix.dev/v1
  baseurl_source: declared
  description: The catalog API from Tedix — 7 operation(s) for catalog.
  name: Tedix Catalog API
  slug: tedix-dev-catalog-api
- baseURL: https://api.tedix.dev/v1
  baseurl_source: declared
  description: The members API from Tedix — 6 operation(s) for members.
  name: Tedix Members API
  slug: tedix-dev-members-api
- baseURL: https://api.tedix.dev/v1
  baseurl_source: declared
  description: The org-usage API from Tedix — 3 operation(s) for org-usage.
  name: Tedix Org Usage API
  slug: tedix-dev-org-usage-api
- baseURL: https://api.tedix.dev/v1
  baseurl_source: declared
  description: The organizations API from Tedix — 10 operation(s) for organizations.
  name: Tedix Organizations API
  slug: tedix-dev-organizations-api
- baseURL: https://api.tedix.dev/v1
  baseurl_source: declared
  description: The tedi-app-assignments API from Tedix — 4 operation(s) for tedi-app-assignments.
  name: Tedix Tedi App Assignments API
  slug: tedix-dev-tedi-app-assignments-api
- baseURL: https://api.tedix.dev/v1
  baseurl_source: declared
  description: The tedi-usage API from Tedix — 2 operation(s) for tedi-usage.
  name: Tedix Tedi Usage API
  slug: tedix-dev-tedi-usage-api
- baseURL: https://api.tedix.dev/v1
  baseurl_source: declared
  description: The tedis API from Tedix — 3 operation(s) for tedis.
  name: Tedix Tedis API
  slug: tedix-dev-tedis-api
- baseURL: https://api.tedix.dev/v1
  baseurl_source: declared
  description: The templates API from Tedix — 3 operation(s) for templates.
  name: Tedix Templates API
  slug: tedix-dev-templates-api
- baseURL: https://api.tedix.dev/v1
  baseurl_source: declared
  description: The tenant-catalog API from Tedix — 3 operation(s) for tenant-catalog.
  name: Tedix Tenant Catalog API
  slug: tedix-dev-tenant-catalog-api
artifact_total: 23
common:
- group: other
  href: https://artifacts.apis.io/tedix-dev/capabilities/tedix-dev-capability-edges.yml
  title: Tedix Business Capability Map
  type: CapabilityMap
  url: capabilities/tedix-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tedix-dev/agentic-access/tedix-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tedix-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/tedix-dev/plans/tedix-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tedix-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tedix-dev/rules/tedix-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/tedix-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/tedix-dev/json-ld/tedix-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tedix-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/tedix-dev/vocabulary/tedix-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tedix-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tedix-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tedix-dev/data-model/tedix-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tedix-dev-data-model.yml
- group: build
  href: https://artifacts.apis.io/tedix-dev/cli/tedix-dev-cli.yml
  title: ''
  type: CLI
  url: cli/tedix-dev-cli.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/tedix-hq/tedix/blob/main/SECURITY.md
- group: design
  href: https://artifacts.apis.io/tedix-dev/errors/tedix-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tedix-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tedix-dev/conformance/tedix-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tedix-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tedix-dev/llms/tedix-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tedix-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/tedix-dev/a2a/tedix-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/tedix-dev-a2a.yml
- group: auth
  href: https://artifacts.apis.io/tedix-dev/well-known/tedix-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tedix-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/tedix-dev/well-known/tedix-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tedix-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/tedix-dev/hosts/tedix-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tedix-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/tedix-dev/vendors/tedix-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tedix-dev-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tedix-dev/authentication/tedix-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tedix-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tedix-dev/security/tedix-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tedix-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tedix-dev/security/tedix-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tedix-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tedix.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tedix.dev/
- group: company
  title: ''
  type: Blog
  url: https://tedix.dev/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tedix.dev/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tedix.dev/privacy/
- group: operate
  title: ''
  type: Contact
  url: https://tedix.dev/contact/
created: '2026-11-25'
description: Tedix provides a unified infrastructure layer for enterprise AI, enabling organizations to share connections, systems, and knowledge across departments. The platform offers tools for building AI stacks, managing tasks, and integrating applications, with a focus on collaboration and data governance. It targets enterprises seeking to streamline AI development and operationalize AI workflows across subsidiaries.
image: https://tedix.dev/_astro/tedix-preview.BhZF5Vsk.jpg
jsonld:
- class_count: 12
  name: Tedix Dev Context
  property_count: 4
  slug: tedix-dev-context
layout: provider
modified: '2026-11-25'
name: Tedix
nav: Providers
network: true
overview: 'Tedix publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including App Adapters API, App Tools API, Apps API, and 11 more. Tagged areas include Artificial Intelligence, Enterprise, Infrastructure, Collaboration, and Data Governance.


  The Tedix catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Tedix''s developer surface includes CLI, authentication, documentation, engineering blog, and 23 more developer resources.'
plans:
- name: Tedix Plans Pricing
  plan_count: 4
  slug: tedix-dev-plans-pricing
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Tedix API Rules
  rule_count: 56
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 7
  slug: tedix-dev-rules
score:
  band: developing
  composite: 48.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 43.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.67
  coverage:
    artifact_dirs: 25
    catalog_earned: 57.8
    catalog_earned_first_party: 12.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 66.7
    developer_ergonomics: 34.3
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: Tedix Authentication
  slug: tedix-dev-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Tedix Domain Security
  slug: tedix-dev-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Tedix Vulnerability Disclosure
  slug: tedix-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: tedix-dev-create-subscription-checkout
  slug: tedix-dev-create-subscription-checkout
  url: https://artifacts.apis.io/tedix-dev/skills/tedix-dev-create-subscription-checkout.md
- name: tedix-dev-install-catalog-app
  slug: tedix-dev-install-catalog-app
  url: https://artifacts.apis.io/tedix-dev/skills/tedix-dev-install-catalog-app.md
slug: tedix-dev
tags:
- Artificial Intelligence
- Enterprise
- Infrastructure
- Collaboration
- Data Governance
website: https://tedix.dev/
---
