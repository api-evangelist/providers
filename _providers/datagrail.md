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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 8.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/datagrail/security/datagrail-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/datagrail-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.datagrail.io
- group: company
  title: ''
  type: About
  url: https://www.datagrail.io/about/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.datagrail.io
- group: docs
  title: ''
  type: APIReference
  url: https://docs.datagrail.io/api/v2
- group: build
  title: ''
  type: Integrations
  url: https://www.datagrail.io/integrations/
- group: auth
  title: ''
  type: Security
  url: https://www.datagrail.io/security/
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.datagrail.io/trust-center/
- group: operate
  title: ''
  type: Status
  url: https://status.datagrail.io/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.datagrail.io/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.datagrail.io/blog/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/datagrail
- group: company
  title: ''
  type: Careers
  url: https://www.datagrail.io/careers/
- group: operate
  title: ''
  type: Contact
  url: https://www.datagrail.io/contact/
- group: operate
  title: ''
  type: Support
  url: mailto:support@datagrail.io
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/datagrail
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/data_grail
created: '2026-05-25'
description: DataGrail is a San Francisco-based data privacy platform founded in 2018 by Daniel Barber and Ignacio Zendejas that helps enterprises automate privacy operations and manage regulatory compliance risk across GDPR, CCPA, and other global privacy regimes. The platform combines a Live Data Map for real-time visibility into where personal data lives across an organization's SaaS and cloud footprint, a Request Manager for orchestrating Data Subject Requests (access, deletion, opt-out) across thousands of downstream systems, a Consent solution for cookie and tracker compliance with automated enforcement, a Risk Management module for privacy and AI risk assessments (PIA, DPIA, AI risk), and an embedded agentic AI named Vera that surfaces context-aware recommendations across the platform. DataGrail exposes a documented public REST API at /api/v2 covering authentication, assessments, privacy requests, opt-out requests, integrations, webhooks, integration files, and consent audit logs,
  alongside an open-source ecosystem on GitHub that includes mobile Consent SDKs for iOS and Android, a Google Tag Manager consent template, and a Terraform AWS ECS module for deploying Request Manager Agents. The company serves enterprise customers including Salesforce, HubSpot, Okta, Netgear, and Dexcom, advertises 2,000+ pre-built integrations across CRM, marketing, communications, HR, data, e-commerce, and support platforms, holds patents on its Live Data Map and Smart Verification technology, is SOC 2 and ISO certified, and is backed by Felicis Ventures, HubSpot Ventures, Okta Ventures, Basis Set Ventures, Cloud Apps Capital, Operator Collective, Thomson Reuters Ventures, and Third Point Ventures.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/datagrail.png
layout: provider
mcp_servers:
- description: Remote MCP server at acme.datagrail.io over HTTP.
  name: DataGrail MCP Server
  slug: datagrail
modified: '2026-05-25'
name: DataGrail
nav: Providers
network: true
overview: 'DataGrail is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Privacy, Privacy Operations, Compliance, GDPR, and CCPA.


  DataGrail''s developer surface includes documentation, API reference, status page, changelog, engineering blog, GitHub presence, support, and 10 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 15.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.08
      facet: regulatory
      mean: 15.1
      score: 14.6
      weight: 0.15
    base: 15.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.41
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 58.3
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 15.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/datagrail/datagrail-2026-06-20T175644.png
security:
- kind: domain-security
  name: DataGrail Domain Security
  slug: datagrail-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: datagrail
tags:
- Privacy
- Privacy Operations
- Compliance
- GDPR
- CCPA
- DSAR
- DSR
- Consent Management
- Cookie Compliance
- Risk Management
- Privacy Impact Assessments
- DPIA
- AI Risk
- Data Mapping
- Data Discovery
- Software-as-a-Service
- Enterprise
website: https://www.datagrail.io
---
