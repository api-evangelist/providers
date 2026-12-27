---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 31.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 1
  name: Cariqa Agentic Access
  operation_count: 22
  slug: cariqa-agentic-access
  summary_line: 22 operations · 9 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://connect.cariqa.com
  baseurl_source: declared
  description: The Billing Details API from Cariqa — 1 operation(s) for billing details.
  name: Cariqa Billing Details API
  slug: cariqa-billing-details-api
- baseURL: https://connect.cariqa.com
  baseurl_source: declared
  description: The Charging Sessions API from Cariqa — 4 operation(s) for charging sessions.
  name: Cariqa Charging Sessions API
  slug: cariqa-charging-sessions-api
- baseURL: https://connect.cariqa.com
  baseurl_source: declared
  description: The Debts API from Cariqa — 1 operation(s) for debts.
  name: Cariqa Debts API
  slug: cariqa-debts-api
- baseURL: https://connect.cariqa.com
  baseurl_source: declared
  description: The Invoices API from Cariqa — 1 operation(s) for invoices.
  name: Cariqa Invoices API
  slug: cariqa-invoices-api
- baseURL: https://connect.cariqa.com
  baseurl_source: declared
  description: The Payments API from Cariqa — 4 operation(s) for payments.
  name: Cariqa Payments API
  slug: cariqa-payments-api
- baseURL: https://connect.cariqa.com
  baseurl_source: declared
  description: The Stations API from Cariqa — 4 operation(s) for stations.
  name: Cariqa Stations API
  slug: cariqa-stations-api
- baseURL: https://connect.cariqa.com
  baseurl_source: declared
  description: The Users API from Cariqa — 2 operation(s) for users.
  name: Cariqa Users API
  slug: cariqa-users-api
artifact_total: 22
collections:
- collection_type: open
  name: Cariqa Connect Billing Details API
  slug: open-cariqa-billing-details-api
- collection_type: open
  name: Cariqa Connect Billing Details Charging Sessions API
  slug: open-cariqa-charging-sessions-api
- collection_type: open
  name: Cariqa Connect Billing Details Debts API
  slug: open-cariqa-debts-api
- collection_type: open
  name: Cariqa Connect Billing Details Invoices API
  slug: open-cariqa-invoices-api
- collection_type: open
  name: Cariqa Connect Billing Details Payments API
  slug: open-cariqa-payments-api
- collection_type: open
  name: Cariqa Connect Billing Details Stations API
  slug: open-cariqa-stations-api
- collection_type: open
  name: Cariqa Connect Billing Details Users API
  slug: open-cariqa-users-api
common:
- group: other
  href: https://artifacts.apis.io/cariqa/capabilities/cariqa-capability-edges.yml
  title: Cariqa Business Capability Map
  type: CapabilityMap
  url: capabilities/cariqa-capability-edges.yml
- group: docs
  href: https://artifacts.apis.io/cariqa/openapi/_original/cariqa-openapi-original.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/cariqa-openapi-original.yml
- group: other
  href: https://artifacts.apis.io/cariqa/overlays/cariqa-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cariqa-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/cariqa/authentication/cariqa-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cariqa-authentication.yml
- group: agent
  href: https://artifacts.apis.io/cariqa/mcp/cariqa-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cariqa-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cariqa/llms/cariqa-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cariqa-llms.txt
- group: agent
  href: https://artifacts.apis.io/cariqa/agentic-access/cariqa-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cariqa-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/cariqa/conventions/cariqa-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cariqa-conventions.yml
- group: design
  href: https://artifacts.apis.io/cariqa/errors/cariqa-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cariqa-problem-types.yml
- group: build
  href: https://artifacts.apis.io/cariqa/errors/cariqa-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/cariqa-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/cariqa/conformance/cariqa-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cariqa-conformance.yml
- group: design
  href: https://artifacts.apis.io/cariqa/lifecycle/cariqa-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cariqa-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/cariqa/changelog/cariqa-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cariqa-changelog.yml
- group: design
  href: https://artifacts.apis.io/cariqa/data-model/cariqa-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cariqa-data-model.yml
- group: start
  href: https://artifacts.apis.io/cariqa/sandbox/cariqa-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/cariqa-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/cariqa/security/cariqa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cariqa-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/cariqa/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cariqa.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.cariqa.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.cariqa.com/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.cariqa.com/getting-started
- group: start
  title: ''
  type: Quickstart
  url: https://docs.cariqa.com/quickstart
- group: operate
  title: ''
  type: Support
  url: https://help.cariqa.com/en/
- group: company
  title: ''
  type: Blog
  url: https://cariqa.com/en/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Cariqa
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cariqa.com/en/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cariqa.com/en/privacy
- group: company
  title: ''
  type: Website
  url: https://cariqa.com/
- group: commercial
  href: https://artifacts.apis.io/cariqa/terms/cariqa-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cariqa-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cariqa/privacy/cariqa-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cariqa-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cariqa/eligibility/cariqa-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cariqa-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cariqa/ai-preferences/cariqa-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cariqa-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cariqa/data-license/cariqa-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cariqa-data-license.yml
created: '2026-07-17'
description: Cariqa provides backend-to-backend payment and access infrastructure for EV charging across Europe. Its Connect API lets OEMs, mobility services, fleets and platforms offer electric-vehicle charging through a single integration — discovering charging stations and live connector availability, creating and managing users, collecting payment methods via Stripe (PSD2/SCA compliant), starting and stopping charging sessions on 900,000+ charge points, and retrieving session history, debts and invoices. Cariqa removes reseller markups so charge point operators set the price drivers pay, while platforms earn a transaction revenue share. Backed by Anthemis and Techstars.
image: https://cdn.prod.website-files.com/665b067716979bea8b47153d/698ef2f263134d677dd448fd_cariqa-og-home-1200x630-v1.png
layout: provider
mcp_servers:
- description: Official hosted MCP server for the Cariqa Connect API. Gives AI coding agents native access to the entire Connect API knowledge base — documentation, code examples, API reference, and guides. Agents c
  name: Cariqa MCP Server
  slug: cariqa-connect
modified: '2026-07-18'
name: Cariqa
nav: Providers
network: true
overview: 'Cariqa publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Billing Details API, Charging Sessions API, Debts API, and 4 more. Tagged areas include Company, EV Charging, Electric Vehicles, Payments, and Mobility.


  The Cariqa catalog on APIs.io includes 1 Spectral governance ruleset.


  Cariqa''s developer surface includes authentication, changelog, sandbox, documentation, API reference, getting-started guide, quickstart, and 26 more developer resources.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Cariqa API Rules
  rule_count: 56
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 9
  slug: cariqa-rules
score:
  band: developing
  composite: 47.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 13.2
      score: 17.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.0
  coverage:
    artifact_dirs: 33
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 63.7
    developer_ergonomics: 64.5
    discoverability: 71.7
    operational_transparency: 19.0
  previous_composite: 47.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: psd2-sca
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 17.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cariqa/cariqa-2026-07-25T204619.png
security:
- kind: authentication
  name: Cariqa Authentication
  slug: cariqa-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Cariqa Domain Security
  slug: cariqa-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: Discover charging stations near a location
  slug: cariqa-discover-stations
  url: https://artifacts.apis.io/cariqa/skills/cariqa-discover-stations.md
- name: Onboard a user and attach a payment method
  slug: cariqa-onboard-user-and-payment
  url: https://artifacts.apis.io/cariqa/skills/cariqa-onboard-user-and-payment.md
- name: Start and stop a charging session
  slug: cariqa-start-and-stop-charging
  url: https://artifacts.apis.io/cariqa/skills/cariqa-start-and-stop-charging.md
slug: cariqa
tags:
- Company
- EV Charging
- Electric Vehicles
- Payments
- Mobility
- E-Mobility
- Charge Point Operator
- Energy
website: https://cariqa.com/
---
