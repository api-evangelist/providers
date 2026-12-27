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
  score: 17.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://otx.alienvault.com/api/v1
  baseurl_source: declared
  description: Indicator of compromise detail lookups and submission
  name: AlienVault Indicators API
  slug: alienvault-indicators-api
- baseURL: https://otx.alienvault.com/api/v1
  baseurl_source: declared
  description: Threat pulses (curated indicator collections)
  name: AlienVault Pulses API
  slug: alienvault-pulses-api
- baseURL: https://otx.alienvault.com/api/v1
  baseurl_source: declared
  description: Search across pulses and users
  name: AlienVault Search API
  slug: alienvault-search-api
- baseURL: https://otx.alienvault.com/api/v1
  baseurl_source: declared
  description: OTX community users
  name: AlienVault Users API
  slug: alienvault-users-api
artifact_total: 13
collections:
- collection_type: open
  name: AlienVault OTX DirectConnect Indicators API
  slug: open-alienvault-indicators-api
- collection_type: open
  name: AlienVault OTX DirectConnect Indicators Pulses API
  slug: open-alienvault-pulses-api
- collection_type: open
  name: AlienVault OTX DirectConnect Indicators Search API
  slug: open-alienvault-search-api
- collection_type: open
  name: AlienVault OTX DirectConnect Indicators Users API
  slug: open-alienvault-users-api
common:
- group: other
  href: https://artifacts.apis.io/alienvault/capabilities/alienvault-capability-edges.yml
  title: AlienVault Business Capability Map
  type: CapabilityMap
  url: capabilities/alienvault-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://alienvault.com
- group: other
  title: AT&T
  type: ParentCompany
  url: https://apis.io/providers/att/
- group: other
  href: https://artifacts.apis.io/alienvault/overlays/alienvault-otx-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/alienvault-otx-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://otx.alienvault.com/api
- group: docs
  title: ''
  type: Documentation
  url: https://otx.alienvault.com/api
- group: docs
  title: ''
  type: APIReference
  url: https://otx.alienvault.com/api
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AlienVault-Labs
- group: start
  title: ''
  type: SignUp
  url: https://otx.alienvault.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://otx.alienvault.com/terms/
- group: build
  href: https://artifacts.apis.io/alienvault/packages/alienvault-packages.yml
  title: ''
  type: Packages
  url: packages/alienvault-packages.yml
- group: build
  href: https://artifacts.apis.io/alienvault/packages/alienvault-packages.yml
  title: ''
  type: SDKs
  url: packages/alienvault-packages.yml
- group: agent
  href: https://artifacts.apis.io/alienvault/mcp/alienvault-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/alienvault-mcp.yml
- group: agent
  href: https://artifacts.apis.io/alienvault/llms/alienvault-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/alienvault-llms.txt
- group: auth
  href: https://artifacts.apis.io/alienvault/authentication/alienvault-authentication.yml
  title: ''
  type: Authentication
  url: authentication/alienvault-authentication.yml
- group: auth
  href: https://artifacts.apis.io/alienvault/security/alienvault-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alienvault-domain-security.yml
- group: design
  href: https://artifacts.apis.io/alienvault/conventions/alienvault-conventions.yml
  title: ''
  type: Conventions
  url: conventions/alienvault-conventions.yml
- group: design
  href: https://artifacts.apis.io/alienvault/data-model/alienvault-data-model.yml
  title: ''
  type: DataModel
  url: data-model/alienvault-data-model.yml
- group: design
  href: https://artifacts.apis.io/alienvault/conformance/alienvault-conformance.yml
  title: ''
  type: Conformance
  url: conformance/alienvault-conformance.yml
- group: design
  href: https://artifacts.apis.io/alienvault/lifecycle/alienvault-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/alienvault-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/alienvault/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
created: '2026-07-17'
description: AlienVault is the security company behind the Open Threat Exchange (OTX), one of the largest open threat-intelligence communities in the world. OTX lets security practitioners and researchers create and share "pulses" — curated collections of indicators of compromise (IOCs) such as malicious IPs, domains, hostnames, URLs, file hashes, and CVEs — and consume that shared intelligence to automatically update their defensive infrastructure. The OTX DirectConnect API provides programmatic access to subscribed pulses, indicator detail lookups across multiple facets (general, geo, malware, passive DNS, reputation, URL lists), pulse and user search, and indicator submission for analysis. Authentication is via an X-OTX-API-KEY header. AlienVault was acquired by AT&T in 2018, becoming AT&T Cybersecurity, and OTX now operates under the LevelBlue brand. An official Python SDK (OTXv2) is published on PyPI and GitHub.
image: https://otx.alienvault.com/static/otx/img/otx_logo.png
layout: provider
modified: '2026-09-16'
name: AlienVault
nav: Providers
network: true
overview: 'AlienVault publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Indicators API, Pulses API, Search API, and 1 more. Tagged areas include Company, Security, Threat Intelligence, Cybersecurity, and Open Threat Exchange.


  The AlienVault catalog on APIs.io includes 1 Spectral governance ruleset.


  AlienVault''s developer surface includes documentation, API reference, signup flow, authentication, and 17 more developer resources.'
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: AlienVault API Rules
  rule_count: 51
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 2
  slug: alienvault-rules
score:
  band: emerging
  composite: 25.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 26.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.25
  coverage:
    artifact_dirs: 22
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 48.7
    developer_ergonomics: 20.3
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 25.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/alienvault/alienvault-2026-07-25T195617.png
security:
- kind: authentication
  name: AlienVault Authentication
  slug: alienvault-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: AlienVault Domain Security
  slug: alienvault-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Look up a threat indicator in OTX
  slug: alienvault-lookup-indicator
  url: https://artifacts.apis.io/alienvault/skills/alienvault-lookup-indicator.md
- name: Monitor subscribed threat pulses
  slug: alienvault-monitor-pulses
  url: https://artifacts.apis.io/alienvault/skills/alienvault-monitor-pulses.md
slug: alienvault
tags:
- Company
- Security
- Threat Intelligence
- Cybersecurity
- Open Threat Exchange
- Indicators of Compromise
- Threat Feeds
website: https://alienvault.com
---
