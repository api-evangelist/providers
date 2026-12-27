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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/image-api/security/image-api-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/image-api-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/image-api/security/image-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/image-api-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.docufree.com/
- group: company
  title: ''
  type: Legacy Website
  url: https://www.imageapi.com/
- group: other
  title: ''
  type: Services
  url: https://www.docufree.com/services/
- group: operate
  title: ''
  type: Contact
  url: https://www.docufree.com/contact/
- group: build
  title: ''
  type: Integrations
  url: https://www.docufree.com/partners/
- group: company
  title: ''
  type: Blog
  url: https://www.docufree.com/feed/
created: '2024-11-13'
description: Image API was a digital business automation company specializing in the digitization, optimization, and management of business processes, forms, and content. The company has rebranded as Docufree and provides enterprise services including document scanning and imaging, digital mailroom automation, business process automation (RPA/AI), electronic signature, cloud document management, and outbound print and mail. Despite the legacy brand name "Image API", the company does not publish a public developer API or API portal. This repository tracks APIs, SDKs, and developer resources should they become available.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/image-api.png
layout: provider
modified: '2026-04-28'
name: Image API
nav: Providers
network: true
overview: 'Image API is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Business Process Automation, Digital Mailroom, Digitization, Document Management, and E-Signature.


  Image API''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 34
score:
  band: minimal
  composite: 5.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 6.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.33
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 5.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/image-api/image-api-2026-06-20T183239.png
security:
- kind: domain-security
  name: Image API Domain Security
  slug: image-api-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Image API Trust Center
  slug: image-api-trust-center
  summary_line: SOC 2, PCI DSS, HIPAA
slug: image-api
tags:
- Business Process Automation
- Digital Mailroom
- Digitization
- Document Management
- E-Signature
- Forms
website: https://www.docufree.com/
---
