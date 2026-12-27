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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'REST API for the Stairwell threat-intelligence platform: manage assets and forwarders, query object metadata/detonation/sightings/variants, manage and scan YARA rules, upload and correlate threat repo'
  name: Stairwell API
  slug: stairwell-api
artifact_total: 9
asyncapis:
- description: ''
  name: Stairwell Events Webhooks
  slug: stairwell-events-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://www.stairwell.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.stairwell.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.stairwell.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.stairwell.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.stairwell.com/docs/api-quickstart
- group: company
  title: ''
  type: Blog
  url: https://stairwell.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://docs.stairwell.com/docs/who-to-contact
- group: start
  title: ''
  type: Login
  url: https://app.stairwell.com/login
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.stairwell.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stairwell.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://stairwell.com/website-terms-and-conditions/
- group: agent
  href: https://artifacts.apis.io/stairwell/llms/stairwell-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stairwell-llms.txt
- group: agent
  href: https://artifacts.apis.io/stairwell/mcp/stairwell-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/stairwell-mcp.yml
- group: auth
  href: https://artifacts.apis.io/stairwell/authentication/stairwell-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stairwell-authentication.yml
- group: design
  href: https://artifacts.apis.io/stairwell/asyncapi/stairwell-events-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/stairwell-events-webhooks.yml
- group: design
  href: https://artifacts.apis.io/stairwell/conventions/stairwell-conventions.yml
  title: ''
  type: Conventions
  url: conventions/stairwell-conventions.yml
- group: design
  href: https://artifacts.apis.io/stairwell/lifecycle/stairwell-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/stairwell-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/stairwell/errors/stairwell-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/stairwell-problem-types.yml
- group: design
  href: https://artifacts.apis.io/stairwell/conformance/stairwell-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stairwell-conformance.yml
- group: design
  href: https://artifacts.apis.io/stairwell/data-model/stairwell-data-model.yml
  title: ''
  type: DataModel
  url: data-model/stairwell-data-model.yml
- group: agent
  href: https://artifacts.apis.io/stairwell/well-known/stairwell-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/stairwell-well-known.yml
- group: auth
  href: https://artifacts.apis.io/stairwell/security/stairwell-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stairwell-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/stairwell/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/stairwell/terms/stairwell-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/stairwell-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/stairwell/privacy/stairwell-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/stairwell-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/stairwell/compliance/stairwell-compliance.yml
  title: ''
  type: Attestations
  url: compliance/stairwell-compliance.yml
- group: other
  href: https://artifacts.apis.io/stairwell/eligibility/stairwell-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/stairwell-eligibility.yml
created: '2026-07-17'
description: Stairwell is a private-by-design threat intelligence and detection platform that gives security teams a continuously reanalyzed, isolated store of their own files as an alternative to crowdsourced public services like VirusTotal. Its products span AI triage and static/behavioral malware analysis, malware variant discovery, Run-to-Ground incident scoping, and an encrypted Private Vault with retroactive detection as threat intelligence evolves. Stairwell exposes a REST API at app.stairwell.com/v1 (bearer-token auth) covering assets and forwarders, objects and detonation, sightings and variants, YARA rule management and ad-hoc scanning, threat reports and IOC correlation, network intelligence (hostname/IP/ASN WHOIS, cloud-provider lookups), plus outbound event-notification webhooks and an official hosted MCP server for read-only agent access. Added to the API Evangelist network from Accel's portfolio and enriched from Stairwell's public developer surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/stairwell.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.api.stairwell.com over HTTP.
  name: Stairwell MCP Server
  slug: stairwell-mcp
modified: '2026-07-21'
name: Stairwell
nav: Providers
network: true
overview: 'Stairwell is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Threat Intelligence, Malware Analysis, and Cybersecurity.


  The Stairwell catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Stairwell''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, authentication, and 21 more developer resources.'
random_paper: 23
score:
  band: developing
  composite: 41.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.74
      facet: regulatory
      mean: 15.1
      score: 26.7
      weight: 0.15
    base: 40.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.75
  coverage:
    artifact_dirs: 23
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 4.5
    contract_quality: 39.0
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 7.1
  previous_composite: 41.8
  provenance:
    conformance: derived
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/stairwell/stairwell-2026-08-17T082059.png
security:
- kind: authentication
  name: Stairwell Authentication
  slug: stairwell-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Stairwell Domain Security
  slug: stairwell-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Stairwell Trust Center
  slug: stairwell-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: Sweep your environment for newly disclosed IOCs
  slug: stairwell-ioc-sweep
  url: https://artifacts.apis.io/stairwell/skills/stairwell-ioc-sweep.md
- name: Triage a suspicious file with Stairwell
  slug: stairwell-triage-a-file
  url: https://artifacts.apis.io/stairwell/skills/stairwell-triage-a-file.md
- name: Hunt the historical corpus with a YARA rule
  slug: stairwell-yara-hunt
  url: https://artifacts.apis.io/stairwell/skills/stairwell-yara-hunt.md
slug: stairwell
tags:
- Company
- Security
- Threat Intelligence
- Malware Analysis
- Cybersecurity
- Threat Detection
- YARA
- Incident Response
website: https://www.stairwell.com/
---
