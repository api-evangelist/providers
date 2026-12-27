---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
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
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/revamp/hosts/revamp-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/revamp-hosts.yml
- group: build
  href: https://artifacts.apis.io/revamp/integrations/revamp-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/revamp-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/revamp/vendors/revamp-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/revamp-vendors.yml
- group: auth
  href: https://artifacts.apis.io/revamp/security/revamp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/revamp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getrevamp.ai
- group: company
  title: ''
  type: Blog
  url: https://www.getrevamp.ai/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getrevamp.ai/privacy
- group: other
  title: ''
  type: DataProcessing
  url: https://www.getrevamp.ai/dpa
- group: docs
  title: ''
  type: Documentation
  url: https://docs.getrevamp.ai/
- group: start
  title: ''
  type: Login
  url: https://platform.getrevamp.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/revamp-ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/revamp-ai
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.getrevamp.ai/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://www.getrevamp.ai/dpa
coverage:
  checked: '2026-12-23'
  detail: Revamp's documentation host docs.getrevamp.ai redirects every path (including /llms.txt and /openapi.json) to a "Sign in required" page asking readers to sign in to Revamp Flow-er first, and platform.getrevamp.ai redirects to the auth.getrevamp.ai login, so no API reference or contract is publicly readable.
  evidence:
  - status: 200
    url: https://docs.getrevamp.ai/
  - status: 200
    url: https://docs.getrevamp.ai/openapi.json
  - status: 200
    url: https://platform.getrevamp.ai/
  reason: customer-only-docs
  state: gated
created: '2026-12-23'
description: Revamp offers AI‑driven agents that research account history, re‑engage leads, qualify interest, and book meetings for sales teams. The service integrates with existing tools such as CRM and ERP systems, using prior conversations and deal data to automate follow‑through and hand off ready buyers. It is marketed to organizations that need to turn scattered sales context into qualified outreach and scheduled meetings.
image: https://www.getrevamp.ai/og-image.png
layout: provider
modified: '2026-12-23'
name: Revamp
nav: Providers
network: true
overview: 'Revamp is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include AI Agents, Lead Qualification, CRM Integration, and Lifecycle Marketing.


  Revamp''s developer surface includes engineering blog, documentation, and 12 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 11.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.28
  coverage:
    artifact_dirs: 6
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 39.3
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Revamp Domain Security
  slug: revamp-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: revamp
tags:
- AI Agents
- Lead Qualification
- CRM Integration
- Lifecycle Marketing
website: https://www.getrevamp.ai
---
