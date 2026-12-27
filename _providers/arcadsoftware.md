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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/arcadsoftware/security/arcadsoftware-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/arcadsoftware-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/arcadsoftware/well-known/arcadsoftware-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/arcadsoftware-security.txt
- group: auth
  href: https://artifacts.apis.io/arcadsoftware/well-known/arcadsoftware-arcadsoftware-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/arcadsoftware-arcadsoftware-security.txt
- group: agent
  href: https://artifacts.apis.io/arcadsoftware/well-known/arcadsoftware-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/arcadsoftware-well-known.yml
- group: other
  href: https://artifacts.apis.io/arcadsoftware/hosts/arcadsoftware-hosts.yml
  title: ''
  type: Hosts
  url: hosts/arcadsoftware-hosts.yml
- group: other
  href: https://artifacts.apis.io/arcadsoftware/vendors/arcadsoftware-vendors.yml
  title: ''
  type: Vendors
  url: vendors/arcadsoftware-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.arcadsoftware.com/privacy-policy/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.arcadsoftware.com
- group: auth
  href: https://artifacts.apis.io/arcadsoftware/security/arcadsoftware-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/arcadsoftware-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/arcadsoftware/security/arcadsoftware-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arcadsoftware-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.arcadsoftware.com/
- group: other
  href: https://artifacts.apis.io/arcadsoftware/privacy/arcadsoftware-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/arcadsoftware-privacy-policy.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://email.arcadsoftware.com/mcp
  - status: 403
    url: https://info.arcadsoftware.com/mcp
  - status: 200
    url: https://arcadsoftware.com/
  reason: no-developer-program
  state: none
created: '2026-10-20'
description: ARCAD Software provides enterprise content management and digital transformation solutions, enabling organizations to manage documents, workflows, and data across on-premises and cloud environments. Their platform offers robust features such as document capture, indexing, secure storage, collaborative editing, and integration with third‑party systems. ARCAD focuses on delivering scalable, compliant, and user‑friendly tools for sectors like healthcare, finance, and public administration, helping clients improve efficiency, reduce operational costs, and meet regulatory requirements.
image: https://www.arcadsoftware.com/wp-content/uploads/2025/09/arcad-software-logo-270.png
layout: provider
modified: '2026-10-20'
name: ARCAD Software
nav: Providers
network: true
overview: ARCAD Software is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise Content Management, Digital Transformation, IBM-i, and DevOps.
random_paper: 22
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.12
      facet: regulatory
      mean: 15.1
      score: 15.9
      weight: 0.15
    base: 11.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.67
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 58.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/arcadsoftware/arcadsoftware-2026-11-03T121056.png
security:
- kind: domain-security
  name: ARCAD Software Domain Security
  slug: arcadsoftware-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: ARCAD Software Vulnerability Disclosure
  slug: arcadsoftware-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: arcadsoftware
tags:
- Company
- Enterprise Content Management
- Digital Transformation
- IBM-i
- DevOps
website: https://www.arcadsoftware.com/
---
