---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/saga-ai/security/saga-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/saga-ai-trust-center.yml
- group: design
  href: https://artifacts.apis.io/saga-ai/conformance/saga-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/saga-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/saga-ai/llms/saga-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/saga-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/saga-ai/well-known/saga-ai-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/saga-ai-app-security.txt
- group: agent
  href: https://artifacts.apis.io/saga-ai/well-known/saga-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/saga-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/saga-ai/hosts/saga-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/saga-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/saga-ai/integrations/saga-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/saga-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/saga-ai/vendors/saga-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/saga-ai-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.usesaga.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.usesaga.ai/guides/cms-0057-f
- group: auth
  href: https://artifacts.apis.io/saga-ai/security/saga-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/saga-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.usesaga.ai/
- group: start
  title: ''
  type: Login
  url: https://app.usesaga.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.usesaga.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.usesaga.ai/terms-and-conditions
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/102820110/
- group: company
  title: ''
  type: Crunchbase
  url: https://www.crunchbase.com/organization/saga-ai
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.usesaga.ai/privacy-policy
coverage:
  checked: '2026-12-23'
  detail: Saga sells EHR-embedded AI agents that act through a practice user account ("no API integration is required", per its llms.txt), and neither its site, its llms.txt index of 56 pages, nor api/app/trust hosts expose any OpenAPI, GraphQL, MCP or developer docs.
  evidence:
  - status: 200
    url: https://www.usesaga.ai/llms.txt
  - status: 200
    url: https://www.usesaga.ai/
  - status: 200
    url: https://app.usesaga.ai/
  - status: 200
    url: https://trust.usesaga.ai/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Saga (usesaga.ai; also known as Saga AI, legal entity Tile Technologies SH ABC Corp.) is a Y Combinator-backed healthcare company that deploys AI agents onto the patient-access back office of medical practices, physician groups and health systems. Its voice agents answer inbound patient calls and book, reschedule or cancel appointments, and its document agents read referrals, faxes and forms, verify eligibility with X12 270/271 checks, and assemble and track prior authorizations inside EHRs such as Epic, Oracle Health, athenahealth and eClinicalWorks. Saga states its computer-use agents work through an EHR user account so no API integration is required, and it publishes no public developer API.
image: https://www.usesaga.ai/opengraph-image
layout: provider
modified: '2026-12-23'
name: Saga
nav: Providers
network: true
overview: 'Saga is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Artificial Intelligence, AI Agents, and Prior Authorization.


  Saga''s developer surface includes documentation and 17 more developer resources.'
plans:
- name: Saga Plans Pricing
  plan_count: 0
  slug: saga-ai-plans-pricing
random_paper: 19
score:
  band: emerging
  composite: 20.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.65
      facet: regulatory
      mean: 12.1
      score: 23.1
      weight: 0.15
    base: 18.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.34
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 9.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 23.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Saga Domain Security
  slug: saga-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Saga Trust Center
  slug: saga-ai-trust-center
  summary_line: trust center published
slug: saga-ai
tags:
- Company
- Healthcare
- Artificial Intelligence
- AI Agents
- Prior Authorization
- Patient Access
- Electronic Health Records
- Voice Agents
website: https://www.usesaga.ai/
---
