---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote streamable-HTTP MCP server published by EverHealth in the official MCP Registry as io.everhealth/drchrono-sales ("Book a live DrChrono EHR demo with the DrChrono sales team"). Its live tools/li
  name: DrChrono Sales MCP Server
  slug: drchrono-sales-mcp
artifact_total: 6
common:
- group: design
  href: https://artifacts.apis.io/everhealth-io/conventions/everhealth-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/everhealth-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/everhealth-io/conventions/everhealth-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/everhealth-io-conventions.yml
- group: agent
  href: https://artifacts.apis.io/everhealth-io/llms/everhealth-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/everhealth-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/everhealth-io/well-known/everhealth-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/everhealth-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/everhealth-io/hosts/everhealth-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/everhealth-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/everhealth-io/integrations/everhealth-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/everhealth-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/everhealth-io/vendors/everhealth-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/everhealth-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/everhealth-io/security/everhealth-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/everhealth-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.everhealth.com/
- group: company
  title: ''
  type: Blog
  url: https://www.everhealth.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.everhealth.com/everhealth-terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.everhealth.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/everhealth
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/everhealthsolutions/
created: '2026-12-25'
description: EverHealth is the healthcare technology business of EverCommerce. It brings together specialized platforms for clinical care, revenue cycle and patient communication, including the DrChrono EHR and practice management platform, CollaborateMD medical billing, Updox patient communication and iSalus Healthcare,. Under its io.everhealth namespace in the official MCP Registry it publishes a remote DrChrono sales MCP server (drchrono.mcp.everhealth.io/mcp) for DrChrono plans, implementation questions and booking sales demos. DrChrono's own developer APIs are profiled separately under the drchrono slug.
examples:
- key_count: 3
  name: EverHealth Drchrono Sales Mcp Initialize
  slug: everhealth-io-drchrono-sales-mcp-initialize
image: https://www.everhealth.com/wp-content/uploads/Favicon_EverHealth_Dark.svg
json_schemas:
- name: Everhealth Io Drchrono Sales Mcp Tools List
  property_count: 0
  slug: everhealth-io-drchrono-sales-mcp-tools-list
layout: provider
mcp_servers:
- description: ''
  name: EverHealth MCP Server
  slug: mcp
modified: '2026-12-25'
name: EverHealth
nav: Providers
network: true
overview: 'EverHealth is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Health Tech, Electronic Health Records, and Medical Billing.


  EverHealth''s developer surface includes engineering blog and 13 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 16.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 12.1
      score: 12.2
      weight: 0.15
    base: 16.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.07
  coverage:
    artifact_dirs: 14
    catalog_earned: 42.4
    catalog_earned_first_party: 0.0
    catalog_gap: 72.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 16.3
    developer_ergonomics: 2.3
    discoverability: 75.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: EverHealth Authentication
  slug: everhealth-io-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: EverHealth Domain Security
  slug: everhealth-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: everhealth-io
tags:
- Company
- Healthcare
- Health Tech
- Electronic Health Records
- Medical Billing
- Revenue Cycle Management
- Patient Communication
- MCP
website: https://www.everhealth.com/
---
