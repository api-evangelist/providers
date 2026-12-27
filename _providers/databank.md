---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: bearer
    cli: na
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.databank.com/v1
  baseurl_source: declared
  description: The Portal API from DataBank, for portal.
  name: DataBank Portal API
  slug: databank-portal-api
- baseURL: https://api.databank.com/v1
  baseurl_source: declared
  description: The Ticket Events API from DataBank, for ticket events.
  name: DataBank Ticket Events API
  slug: databank-ticket-events-api
- baseURL: https://api.databank.com/v1
  baseurl_source: declared
  description: The Tickets API from DataBank, for tickets.
  name: DataBank Tickets API
  slug: databank-tickets-api
- baseURL: https://api.databank.com/v1
  baseurl_source: declared
  description: The User Identities API from DataBank, for user identities.
  name: DataBank User Identities API
  slug: databank-user-identities-api
- baseURL: https://api.databank.com/v1
  baseurl_source: declared
  description: The Users API from DataBank, for users.
  name: DataBank Users API
  slug: databank-users-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/databank/capabilities/databank-capability-edges.yml
  title: DataBank Business Capability Map
  type: CapabilityMap
  url: capabilities/databank-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/databank/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/databank/data-model/databank-data-model.yml
  title: ''
  type: DataModel
  url: data-model/databank-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.databank.com/
- group: design
  href: https://artifacts.apis.io/databank/errors/databank-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/databank-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/databank/llms/databank-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/databank-llms.txt
- group: agent
  href: https://artifacts.apis.io/databank/well-known/databank-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/databank-well-known.yml
- group: other
  href: https://artifacts.apis.io/databank/hosts/databank-hosts.yml
  title: ''
  type: Hosts
  url: hosts/databank-hosts.yml
- group: other
  href: https://artifacts.apis.io/databank/vendors/databank-vendors.yml
  title: ''
  type: Vendors
  url: vendors/databank-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.databank.com/terms-of-use/
- group: operate
  title: ''
  type: Support
  url: https://www.databank.com/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.databank.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.databank.com/about/newsroom/
- group: other
  title: ''
  type: Leadership
  url: https://www.databank.com/about/leadership/
- group: company
  title: ''
  type: Blog
  url: https://www.databank.com/resources/blog/
- group: auth
  href: https://artifacts.apis.io/databank/security/databank-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/databank-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/databank/security/databank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/databank-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.databank.com
created: '2026-11-30'
description: DataBank provides enterprise-grade data center solutions across the United States and internationally, offering colocation, interconnection, and high‑performance infrastructure services. Their portfolio includes scalable power, cooling, and network assets designed for reliability, security, and compliance, serving industries such as research, finance, and technology. DataBank emphasizes customer support, flexible designs, and sustainable practices to meet diverse workload demands.
image: https://www.databank.com/wp-content/uploads/2026/11/DataBank.jpg
layout: provider
modified: '2026-11-30'
name: DataBank
nav: Providers
network: true
overview: 'DataBank publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Portal API, Ticket Events API, Tickets API, and 2 more. Tagged areas include Data Center, Colocation, Interconnection, Cloud Services, and Compliance.


  DataBank''s developer surface includes support, engineering blog, and 16 more developer resources.'
random_paper: 22
score:
  band: thin
  composite: 27.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.0
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 49.8
    developer_ergonomics: 8.7
    discoverability: 76.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.0
  provenance:
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: DataBank Domain Security
  slug: databank-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: DataBank Trust Center
  slug: databank-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, HIPAA, FedRAMP, GDPR, CSA STAR, FIPS 140
skill_count: 4
skills:
- name: databank-create-and-view-ticket
  slug: databank-create-and-view-ticket
  url: https://artifacts.apis.io/databank/skills/databank-create-and-view-ticket.md
- name: databank-create-and-view-user
  slug: databank-create-and-view-user
  url: https://artifacts.apis.io/databank/skills/databank-create-and-view-user.md
- name: databank-ticket-events-list-and-view
  slug: databank-ticket-events-list-and-view
  url: https://artifacts.apis.io/databank/skills/databank-ticket-events-list-and-view.md
- name: databank-user-identities-manage
  slug: databank-user-identities-manage
  url: https://artifacts.apis.io/databank/skills/databank-user-identities-manage.md
slug: databank
tags:
- Data Center
- Colocation
- Interconnection
- Cloud Services
- Compliance
- Managed Service
website: https://www.databank.com
---
