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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for the KACE Systems Management Appliance. Authenticated KACE SMA users can manage appliance data across the Asset, Inventory, Managed Install, Scripting, User, and Service Desk modules. Requ
  name: KACE Systems Management Appliance (SMA) API
  slug: kace-systems-management-appliance-sma-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/kace/security/kace-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kace-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.quest.com/kace/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.quest.com/kace/
- group: docs
  title: ''
  type: Documentation
  url: https://support.quest.com/kace-systems-management-appliance/technical-documents
- group: docs
  title: ''
  type: APIReference
  url: https://support.quest.com/technical-documents/kace-systems-management-appliance/15.0/api-reference-guide
- group: operate
  title: ''
  type: Support
  url: https://support.quest.com/kace-systems-management-appliance
- group: auth
  title: ''
  type: Authentication
  url: https://raw.githubusercontent.com/api-evangelist/kace/refs/heads/main/authentication/kace-authentication.yml
- group: design
  href: https://artifacts.apis.io/kace/lifecycle/kace-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kace-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://support.quest.com/kb/4268357/kace-software-product-support-lifecycle-policy
- group: design
  href: https://artifacts.apis.io/kace/conformance/kace-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kace-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kace/llms/kace-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kace-llms.txt
created: '2026-07-17'
description: KACE is the endpoint and systems management product line from Quest Software, originally founded in 2003 as KACE Networks (backed by Norwest Venture Partners, Sigma Partners, and Focus Ventures), acquired by Dell in 2010, and now sold as Quest KACE. The portfolio centers on the KACE Systems Management Appliance (SMA) for inventory, patching, software distribution, scripting, and service desk; the KACE Systems Deployment Appliance (SDA) for OS imaging and provisioning; and KACE Cloud for mobile device management and modern endpoint management. The KACE SMA ships a REST API (JSON and XML) that lets administrators programmatically manage assets, inventory, managed installations, scripting, users, and service-desk tickets on the customer-hosted appliance. This profile enriches the original Norwest portfolio lead with the real Quest KACE identity and its documented API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kace.png
layout: provider
modified: '2026-07-19'
name: Kace
nav: Providers
network: true
overview: 'Kace is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Endpoint Management, Systems Management, IT Asset Management, and Patch Management.


  Kace''s developer surface includes documentation, API reference, support, authentication, and 7 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 6.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 6.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.57
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 6.6
  provenance:
    conformance: derived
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kace/kace-2026-08-07T171122.png
security:
- kind: authentication
  name: Kace Authentication
  slug: kace-authentication
  summary_line: session · 1 scheme
- kind: domain-security
  name: Kace Domain Security
  slug: kace-domain-security
  summary_line: TLSv1.3 · DMARC
slug: kace
tags:
- Company
- Endpoint Management
- Systems Management
- IT Asset Management
- Patch Management
- Service Desk
- Device Management
- Quest Software
website: https://www.quest.com/kace/
---
