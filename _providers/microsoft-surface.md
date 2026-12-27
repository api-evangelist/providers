---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - finops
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
    markdown_negotiation: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The Surface Management API provides enterprise management capabilities for Surface devices through UEFI configuration, firmware updates, and Intune integration. IT administrators can configure device '
  name: Surface Management API
  slug: management-api
artifact_total: 6
common:
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.microsoft.com/en-us/changelog
- group: agent
  href: https://artifacts.apis.io/microsoft-surface/llms/microsoft-surface-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/microsoft-surface-llms.txt
- group: auth
  href: https://artifacts.apis.io/microsoft-surface/well-known/microsoft-surface-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/microsoft-surface-security.txt
- group: agent
  href: https://artifacts.apis.io/microsoft-surface/well-known/microsoft-surface-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/microsoft-surface-well-known.yml
- group: other
  href: https://artifacts.apis.io/microsoft-surface/hosts/microsoft-surface-hosts.yml
  title: ''
  type: Hosts
  url: hosts/microsoft-surface-hosts.yml
- group: other
  href: https://artifacts.apis.io/microsoft-surface/vendors/microsoft-surface-vendors.yml
  title: ''
  type: Vendors
  url: vendors/microsoft-surface-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.microsoft.com/security
- group: other
  title: ''
  type: Leadership
  url: https://news.microsoft.com/leadership
- group: auth
  href: https://artifacts.apis.io/microsoft-surface/security/microsoft-surface-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/microsoft-surface-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-surface/finops/microsoft-surface-finops.yml
  title: ''
  type: FinOps
  url: finops/microsoft-surface-finops.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-surface/security/microsoft-surface-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/microsoft-surface-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/microsoft
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/microsoft-surface
- group: start
  title: ''
  type: Portal
  url: https://portal.azure.com/
- group: company
  title: ''
  type: Website
  url: https://www.microsoft.com/en-us/surface
- group: docs
  title: ''
  type: Documentation
  url: https://learn.microsoft.com/en-us/surface/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.microsoft.com/en-us/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.microsoft.com/en-us/privacystatement
- group: operate
  title: ''
  type: Support
  url: https://support.microsoft.com/surface
- group: build
  title: ''
  type: Integrations
  url: https://www.microsoft.com/en-us/marketplace
- group: company
  title: ''
  type: Blog
  url: https://techcommunity.microsoft.com/t5/s/gxcuf89792/rss/board?board.id=SurfaceITPro
- group: commercial
  href: https://artifacts.apis.io/microsoft-surface/terms/microsoft-surface-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/microsoft-surface-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/microsoft-surface/privacy/microsoft-surface-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/microsoft-surface-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/microsoft-surface/eligibility/microsoft-surface-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/microsoft-surface-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/microsoft-surface/ai-preferences/microsoft-surface-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/microsoft-surface-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-surface/data-license/microsoft-surface-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/microsoft-surface-data-license.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/surface/surface-management-portal
coverage:
  checked: '2026-11-12'
  detail: Surface device management is documented on learn.microsoft.com as SEMM, the Intune-hosted Surface Management Portal and the Surface IT Toolkit, none of which publishes a callable API contract; no Surface package on NuGet and no llms.txt on the Surface docs path.
  evidence:
  - status: 200
    url: https://learn.microsoft.com/en-us/surface/surface-enterprise-management-mode
  - status: 200
    url: https://learn.microsoft.com/en-us/surface/surface-management-portal
  - status: 404
    url: https://learn.microsoft.com/en-us/surface/llms.txt
  reason: no-developer-program
  state: none
created: '2024-01-01'
description: Microsoft Surface is a line of touchscreen-based personal computers and accessories designed and developed by Microsoft. Surface provides enterprise management APIs through UEFI configuration and Intune integration for managing Surface devices at scale. Surface publishes no public REST, GraphQL or MCP contract; management is delivered through Surface Enterprise Management Mode (SEMM), the Surface Management Portal inside Microsoft Intune, and the Surface IT Toolkit.
finops:
- has_sources: false
  method: generated
  name: Microsoft Surface Finops
  primary_unit: request
  service_category: API
  slug: microsoft-surface-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/microsoft-surface.png
layout: provider
modified: '2026-11-12'
name: Microsoft Surface
nav: Providers
network: true
overview: 'Microsoft Surface is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Device Management, Enterprise IT, Firmware, Hardware, and Microsoft.


  Microsoft Surface''s developer surface includes changelog, developer portal, documentation, support, engineering blog, getting-started guide, and 21 more developer resources.'
plans:
- name: Microsoft Surface Plans Pricing
  plan_count: 0
  slug: microsoft-surface-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: Microsoft Surface Rate Limits
  slug: microsoft-surface-rate-limits
score:
  band: emerging
  composite: 26.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 25.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.24
  coverage:
    artifact_dirs: 17
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 76.8
    operational_transparency: 28.6
  previous_composite: 26.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/microsoft-surface/microsoft-surface-2026-06-20T185537.png
security:
- kind: domain-security
  name: Microsoft Surface Domain Security
  slug: microsoft-surface-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Microsoft Surface Vulnerability Disclosure
  slug: microsoft-surface-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: microsoft-surface
tags:
- Device Management
- Enterprise IT
- Firmware
- Hardware
- Microsoft
- Surface
- UEFI
website: https://www.microsoft.com/en-us/surface
---
