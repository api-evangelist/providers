---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  - '{''url'': ''https://ambrahealth.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.intelerad.com/en/client-support-resources/ — a different registrable domain (ambrahealth.com -> intelerad.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 38
  human_in_the_loop: 1
  name: Ambra Health Agentic Access
  operation_count: 62
  slug: ambra-health-agentic-access
  summary_line: 62 operations · 38 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://access.dicomgrid.com/api/v3
  baseurl_source: declared
  description: Account (tenant) administration
  name: Ambra Health Accounts API
  slug: ambra-health-accounts-api
- baseURL: https://access.dicomgrid.com/api/v3
  baseurl_source: declared
  description: User groups
  name: Ambra Health Groups API
  slug: ambra-health-groups-api
- baseURL: https://access.dicomgrid.com/api/v3
  baseurl_source: declared
  description: Namespace permissions, settings, and audit
  name: Ambra Health Namespaces API
  slug: ambra-health-namespaces-api
- baseURL: https://access.dicomgrid.com/api/v3
  baseurl_source: declared
  description: Patient records and merges
  name: Ambra Health Patients API
  slug: ambra-health-patients-api
- baseURL: https://access.dicomgrid.com/api/v3
  baseurl_source: declared
  description: Authentication, session, OAuth, and permissions
  name: Ambra Health Session API
  slug: ambra-health-session-api
- baseURL: https://access.dicomgrid.com/api/v3
  baseurl_source: declared
  description: Study and filter sharing / image exchange
  name: Ambra Health Sharing API
  slug: ambra-health-sharing-api
- baseURL: https://access.dicomgrid.com/api/v3
  baseurl_source: declared
  description: DICOM data, storage, and annotations
  name: Ambra Health Storage & Images API
  slug: ambra-health-storage-images-api
- baseURL: https://access.dicomgrid.com/api/v3
  baseurl_source: declared
  description: DICOM study lifecycle, routing, download, and audit
  name: Ambra Health Studies API
  slug: ambra-health-studies-api
- baseURL: https://access.dicomgrid.com/api/v3
  baseurl_source: declared
  description: User administration and tokens
  name: Ambra Health Users API
  slug: ambra-health-users-api
- baseURL: https://access.dicomgrid.com/api/v3
  baseurl_source: declared
  description: Event webhooks
  name: Ambra Health Webhooks API
  slug: ambra-health-webhooks-api
artifact_total: 28
collections:
- collection_type: open
  name: Ambra Health (InteleShare) v3 Services Public Accounts API
  slug: open-ambra-health-accounts-api
- collection_type: open
  name: Ambra Health (InteleShare) v3 Services Public Accounts Groups API
  slug: open-ambra-health-groups-api
- collection_type: open
  name: Ambra Health (InteleShare) v3 Services Public Accounts Namespaces API
  slug: open-ambra-health-namespaces-api
- collection_type: open
  name: Ambra Health (InteleShare) v3 Services Public Accounts Patients API
  slug: open-ambra-health-patients-api
- collection_type: open
  name: Ambra Health (InteleShare) v3 Services Public Accounts Session API
  slug: open-ambra-health-session-api
- collection_type: open
  name: Ambra Health (InteleShare) v3 Services Public Accounts Sharing API
  slug: open-ambra-health-sharing-api
- collection_type: open
  name: Ambra Health (InteleShare) v3 Services Public Accounts Storage & Images API
  slug: open-ambra-health-storage-images-api
- collection_type: open
  name: Ambra Health (InteleShare) v3 Services Public Accounts Studies API
  slug: open-ambra-health-studies-api
- collection_type: open
  name: Ambra Health (InteleShare) v3 Services Public Accounts Users API
  slug: open-ambra-health-users-api
- collection_type: open
  name: Ambra Health (InteleShare) v3 Services Public Accounts Webhooks API
  slug: open-ambra-health-webhooks-api
- collection_type: open
  name: Ambra Health (InteleShare) v3 Services Public API
  slug: open-ambra-health
common:
- group: other
  href: https://artifacts.apis.io/ambra-health/capabilities/ambra-health-capability-edges.yml
  title: Ambra Health Business Capability Map
  type: CapabilityMap
  url: capabilities/ambra-health-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ambra-health/agentic-access/ambra-health-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ambra-health-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ambra-health/security/ambra-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ambra-health-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ambra-health/authentication/ambra-health-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ambra-health-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dicomgrid
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/intelerad
- group: company
  title: ''
  type: Website
  url: https://ambrahealth.com
- group: docs
  title: ''
  type: Documentation
  url: https://access.dicomgrid.com/api/v3/api.html
- group: commercial
  href: https://artifacts.apis.io/ambra-health/plans/ambra-health-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ambra-health-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ambra-health/rate-limits/ambra-health-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ambra-health-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ambra-health/finops/ambra-health-finops.yml
  title: ''
  type: FinOps
  url: finops/ambra-health-finops.yml
created: '2026-07-05'
description: Ambra Health (now part of Intelerad Medical Systems, and rebranded as InteleShare) is a cloud-based medical image management, exchange, and interoperability platform - a cloud VNA and PACS that lets healthcare providers, patients, and researchers store, view, route, and share diagnostic imaging in real time without a VPN or CD. Its imaging data is DICOM, and its v3 Services Public API (historically the DICOM Grid API) exposes programmatic control over studies, patients, users, groups, accounts, namespaces, sharing, storage/images, and webhooks. The REST API is JSON over HTTPS and is authenticated with a session id (sid) obtained from /session/login. Intelerad acquired Ambra Health in 2021 to form a $1.7B cloud PACS and enterprise-imaging leader.
finops:
- has_sources: true
  method: generated
  name: Ambra Health Finops
  primary_unit: ''
  service_category: Healthcare Medical Imaging Platform
  slug: ambra-health-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ambra-health.png
layout: provider
modified: '2026-07-05'
name: Ambra Health
nav: Providers
network: true
overview: 'Ambra Health publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Accounts API, Groups API, Namespaces API, and 7 more. Tagged areas include Medical Imaging, DICOM, Healthcare, PACS, and Image Exchange.


  The Ambra Health catalog on APIs.io includes 1 Spectral governance ruleset.


  Ambra Health''s developer surface includes authentication, documentation, and 9 more developer resources.'
plans:
- name: Ambra Health Plans Pricing
  plan_count: 3
  slug: ambra-health-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 4
  name: Ambra Health Rate Limits
  slug: ambra-health-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Ambra Health API Rules
  rule_count: 61
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 5
  slug: ambra-health-rules
score:
  band: thin
  composite: 28.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.87
      facet: regulatory
      mean: 12.1
      score: 6.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.42
  coverage:
    artifact_dirs: 15
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 49.6
    developer_ergonomics: 29.1
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 28.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ambra-health/ambra-health-2026-07-25T200031.png
security:
- kind: authentication
  name: Ambra Health Authentication
  slug: ambra-health-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Ambra Health Domain Security
  slug: ambra-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ambra-health
tags:
- Medical Imaging
- DICOM
- Healthcare
- PACS
- Image Exchange
- Interoperability
- VNA
- Cloud Imaging
website: https://ambrahealth.com
---
