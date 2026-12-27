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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 20.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: Xerox Agentic Access
  operation_count: 30
  slug: xerox-agentic-access
  summary_line: 30 operations · 15 acting
api_count: 1
apis:
- description: 'The Xerox MPS-API and Support Assistant API (SA-API) provide a secure common interface allowing third parties to access features in the Xerox hosted technology suite for managed print services. Based '
  name: Xerox Managed Print Services API
  slug: xerox-managed-print-services-api
- description: 'SDK and API framework for building custom applications that run directly on Xerox ConnectKey-enabled multifunction printers and compatible devices. Apps are deployed through the Xerox App Gallery and '
  name: Xerox Extensible Interface Platform (EIP)
  slug: xerox-extensible-interface-platform
- description: Software development kit for integrating with the Xerox FreeFlow production printing platform. Includes interfaces for Prepress, Press, Variable Information (VIPP), and Photo modules enabling custom w
  name: Xerox FreeFlow SDK
  slug: xerox-freeflow-api
- baseURL: https://publicprintapi.services.xerox.com/api/v1
  baseurl_source: declared
  description: End-user license agreement management
  name: Xerox EULA API
  slug: xerox-eula-api
- baseURL: https://publicprintapi.services.xerox.com/api/v1
  baseurl_source: declared
  description: Print job creation, management, and history operations
  name: Xerox Jobs API
  slug: xerox-jobs-api
- baseURL: https://publicprintapi.services.xerox.com/api/v1
  baseurl_source: declared
  description: Provider type listing and management
  name: Xerox Provider Types API
  slug: xerox-provider-types-api
- baseURL: https://publicprintapi.services.xerox.com/api/v1
  baseurl_source: declared
  description: Provider management operations
  name: Xerox Providers API
  slug: xerox-providers-api
- baseURL: https://publicprintapi.services.xerox.com/api/v1
  baseurl_source: declared
  description: Site discovery and management for print locations
  name: Xerox Sites API
  slug: xerox-sites-api
- baseURL: https://publicprintapi.services.xerox.com/api/v1
  baseurl_source: declared
  description: Health and status monitoring
  name: Xerox Status API
  slug: xerox-status-api
artifact_total: 23
collections:
- collection_type: open
  name: Xerox Public Print EULA API
  slug: open-xerox-eula-api
- collection_type: open
  name: Xerox Public Print EULA Jobs API
  slug: open-xerox-jobs-api
- collection_type: open
  name: Xerox Public Print EULA Provider Types API
  slug: open-xerox-provider-types-api
- collection_type: open
  name: Xerox Public Print EULA Providers API
  slug: open-xerox-providers-api
- collection_type: open
  name: Xerox Public Print API
  slug: open-xerox-public-print
- collection_type: open
  name: Xerox Public Print EULA Sites API
  slug: open-xerox-sites-api
- collection_type: open
  name: Xerox Public Print EULA Status API
  slug: open-xerox-status-api
common:
- group: commercial
  href: https://artifacts.apis.io/xerox/plans/xerox-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/xerox-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/xerox/rate-limits/xerox-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/xerox-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/xerox/finops/xerox-finops.yml
  title: ''
  type: FinOps
  url: finops/xerox-finops.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.news.xerox.com/rss.xml
- group: agent
  href: https://artifacts.apis.io/xerox/agentic-access/xerox-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/xerox-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/xerox/security/xerox-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xerox-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/xerox/authentication/xerox-authentication.yml
  title: ''
  type: Authentication
  url: authentication/xerox-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/xerox
- group: company
  title: ''
  type: Website
  url: https://www.xerox.com
- group: other
  title: ''
  type: DeveloperProgram
  url: https://www.xerox.com/en-us/about/developer-program
- group: other
  title: ''
  type: AppGallery
  url: https://appgallery.services.xerox.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.xerox-solutions.net
- group: other
  title: ''
  type: PublicPrintAPI
  url: https://publicprintapi.services.xerox.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.xerox.com/en-us/about/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.xerox.com/en-us/about/privacy
- group: operate
  title: ''
  type: Contact
  url: mailto:xerox.global.developer.program@xerox.com
created: '2024-01-01'
description: Xerox is a global technology company and document management leader providing printing, digital document management, and business process solutions. Xerox offers the Xerox Developer Program providing open, standards-based APIs for integration with ConnectKey multifunction printers, FreeFlow production printing, Managed Print Services (MPS), and the Xerox Public Print Service. The program provides SDKs, APIs, and tools for building custom printing applications, workflow integrations, and enterprise print management solutions.
finops:
- has_sources: true
  method: generated
  name: Xerox Finops
  primary_unit: ''
  service_category: Managed Print Services
  slug: xerox-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/xerox.png
layout: provider
modified: '2026-10-06'
name: Xerox
nav: Providers
network: true
overview: 'Xerox publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including EULA API, Jobs API, Provider Types API, and 6 more. Tagged areas include Document Management, Enterprise, Fortune 500, Managed Print Services, and Print Services.


  The Xerox catalog on APIs.io includes 1 Spectral governance ruleset.


  Xerox''s developer surface includes authentication and 15 more developer resources.'
plans:
- name: Xerox Plans Pricing
  plan_count: 1
  slug: xerox-plans-pricing
press:
- date: ''
  title: Xerox Named a Leader in AI Vendor Landscape 2026 Report
  url: https://www.thecannatareport.com/xerox-is-ai-vendor-leader/
- date: ''
  title: Xerox introduces ITaaS, an AI‑powered ServiceNow ...
  url: https://www.facebook.com/XeroxCorp/posts/xerox-introduces-itaas-an-aipowered-servicenow-platform-that-brings-operations-a/1351026577068304/
- date: ''
  title: Connecticut Children's and Xerox Partner to Introduce New ...
  url: https://www.businesswire.com/news/home/20250314751836/en/Connecticut-Childrens-and-Xerox-Partner-to-Introduce-New-Innovative-AI-driven-Technologies-to-Pediatric-Healthcare
- date: ''
  title: Xerox Launches New AI-Powered Intelligent Document ...
  url: https://www.news.xerox.com/news/xerox-launches-new-ai-powered-intelligent-document-processing-solution
- date: ''
  title: Xerox AI – the future's almost here!
  url: https://www.perfectcolours.com/blog/2018/11/22/xerox-ai-the-futures-almost-here/?srsltid=AfmBOoqAEnZunThO-KFMQdJFUucWJHvzFvh7hZCDOCpuORD4prbBzVA3
random_paper: 6
rate_limits:
- limit_count: 2
  name: Xerox Rate Limits
  slug: xerox-rate-limits
rules:
- authorship: generated
  effective_rule_count: 114
  extends:
  - spectral:oas
  name: Xerox API Rules
  rule_count: 73
  severity_counts:
    error: 66
    hint: 0
    info: 3
    warn: 4
  slug: xerox-rules
score:
  band: thin
  composite: 30.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 29.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.45
  coverage:
    artifact_dirs: 23
    catalog_earned: 40.5
    catalog_earned_first_party: 0.0
    catalog_gap: 74.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 60.0
    developer_ergonomics: 30.2
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 30.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/xerox/xerox-2026-06-20T201703.png
security:
- kind: authentication
  name: Xerox Authentication
  slug: xerox-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: Xerox Domain Security
  slug: xerox-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: xerox
tags:
- Document Management
- Enterprise
- Fortune 500
- Managed Print Services
- Print Services
- Printing
website: https://www.xerox.com
---
