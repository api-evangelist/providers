---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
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
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 0
  name: DataDome Agentic Access
  operation_count: 31
  slug: datadome-agentic-access
  summary_line: 31 operations · 17 acting
api_count: 1
apis:
- description: Bot Protect is DataDome's core bot management product, scoring every request against the platform's threat intelligence and machine-learning models to classify and block automated traffic (scraping, c
  name: DataDome Bot Protect
  slug: bot-protect
- description: Account Protect targets account takeover, fake account creation, and post-login abuse using behavioral, device, and credential signals layered on top of the Bot Protect decisioning core.
  name: DataDome Account Protect
  slug: account-protect
- description: Ad Protect filters invalid traffic from ad-supported properties and protects publishers and advertisers from automated click and impression fraud, leveraging the same signal pipeline as Bot Protect.
  name: DataDome Ad Protect
  slug: ad-protect
- description: Page Protect provides client-side security and Magecart / formjacking defense, inventorying third-party scripts and detecting unauthorized data exfiltration from sensitive pages such as checkout and a
  name: DataDome Page Protect
  slug: page-protect
- description: Agentic Trust is DataDome's product for managing AI-agent traffic, letting customers identify, authenticate, and govern interactions from autonomous agents and LLM-driven crawlers against their web an
  name: DataDome Agentic Trust
  slug: agentic-trust
- description: DDoS Protect mitigates application-layer denial-of-service attacks using the same edge-distributed signal pipeline as Bot Protect, defending APIs and web properties against high-volume automated campa
  name: DataDome DDoS Protect
  slug: ddos-protect
- description: The DataDome JS tag collects browser, device, and behavioral signals that are forwarded to the DataDome decisioning service. The tag is configured per property and loaded asynchronously to avoid impac
  name: DataDome JavaScript Tag
  slug: js-tag
- description: DataDome ships 40+ server-side integrations (web servers, CDNs, application frameworks, API gateways) that forward each request to the DataDome decisioning service and apply the returned verdict. Thes
  name: DataDome Server Modules & SDKs
  slug: server-modules
- description: Native iOS and Android SDKs (with React Native and Flutter wrappers) integrate with common HTTP libraries (OkHttp, Alamofire, Axios, Dio) so DataDome verdicts can be applied to mobile API traffic, not
  name: DataDome Mobile SDKs
  slug: mobile-sdks
- baseURL: https://api-management.datadome.co
  baseurl_source: declared
  description: The Account API from DataDome — 4 operation(s) for account.
  name: DataDome Account API
  slug: datadome-account-api
- baseURL: https://api-management.datadome.co
  baseurl_source: declared
  description: The AccountProtect API from DataDome — 1 operation(s) for accountprotect.
  name: DataDome AccountProtect API
  slug: datadome-accountprotect-api
- baseURL: https://api-management.datadome.co
  baseurl_source: declared
  description: The Endpoints API from DataDome — 2 operation(s) for endpoints.
  name: DataDome Endpoints API
  slug: datadome-endpoints-api
- baseURL: https://api-management.datadome.co
  baseurl_source: declared
  description: The Priorities API from DataDome — 3 operation(s) for priorities.
  name: DataDome Priorities API
  slug: datadome-priorities-api
- baseURL: https://api-management.datadome.co
  baseurl_source: declared
  description: The Templates API from DataDome — 2 operation(s) for templates.
  name: DataDome Templates API
  slug: datadome-templates-api
- baseURL: https://api-management.datadome.co
  baseurl_source: declared
  description: The TrustedProxies API from DataDome — 2 operation(s) for trustedproxies.
  name: DataDome TrustedProxies API
  slug: datadome-trustedproxies-api
- baseURL: https://api-management.datadome.co
  baseurl_source: declared
  description: The VerifiedModels API from DataDome — 1 operation(s) for verifiedmodels.
  name: DataDome VerifiedModels API
  slug: datadome-verifiedmodels-api
- baseURL: https://js.datadome.co
  baseurl_source: declared
  description: The Custom Rules API from DataDome — 2 operation(s) for custom rules.
  name: DataDome Custom Rules API
  slug: datadome-custom-rules-api
artifact_total: 34
collections:
- collection_type: open
  name: DataDome Management Account API
  slug: open-datadome-account-api
- collection_type: open
  name: DataDome Management Account AccountProtect API
  slug: open-datadome-accountprotect-api
- collection_type: open
  name: DataDome Management Account CustomRules API
  slug: open-datadome-customrules-api
- collection_type: open
  name: DataDome Management Account Endpoints API
  slug: open-datadome-endpoints-api
- collection_type: open
  name: DataDome Management Account Priorities API
  slug: open-datadome-priorities-api
- collection_type: open
  name: DataDome Management Account Templates API
  slug: open-datadome-templates-api
- collection_type: open
  name: DataDome Management Account TrustedProxies API
  slug: open-datadome-trustedproxies-api
- collection_type: open
  name: DataDome Management Account VerifiedModels API
  slug: open-datadome-verifiedmodels-api
- collection_type: open
  name: DataDome Management API
  slug: open-datadome
common:
- group: commercial
  href: https://artifacts.apis.io/datadome/plans/datadome-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/datadome-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/datadome/rate-limits/datadome-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/datadome-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/datadome/finops/datadome-finops.yml
  title: ''
  type: FinOps
  url: finops/datadome-finops.yml
- group: agent
  href: https://artifacts.apis.io/datadome/agentic-access/datadome-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/datadome-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/datadome/security/datadome-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/datadome-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/datadome/authentication/datadome-authentication.yml
  title: ''
  type: Authentication
  url: authentication/datadome-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://datadome.co/
- group: other
  title: ''
  type: Products
  url: https://datadome.co/products/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.datadome.co/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.datadome.co/reference
- group: company
  title: ''
  type: Blog
  url: https://datadome.co/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/DataDome
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/datadome/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/datadome
- group: operate
  title: ''
  type: Status
  url: https://status.datadome.co/
- group: operate
  title: ''
  type: Contact
  url: https://datadome.co/contact/
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.datadome.co/llms.txt
created: '2026-05-23'
description: DataDome is a real-time bot and online fraud protection platform that inspects every web, mobile, and API request and decides — within milliseconds — whether it should be allowed, challenged, or blocked. The platform combines a JavaScript tag and mobile SDKs (iOS, Android, React Native, Flutter) on the client side with 40+ server-side integrations (Nginx, Apache, IIS, OpenResty, HAProxy, Cloudflare Workers, AWS CloudFront, Fastly, Bunny, Node.js, Python ASGI, Go, Ruby, Java, ASP.NET Core, Kong, Apigee, Tyk, Traefik) that forward signals to DataDome's decisioning service. Products in the platform include Bot Protect, Account Protect, Ad Protect, Page Protect, Priority Protect, Agentic Trust (governing AI agent traffic), and DDoS Protect.
finops:
- has_sources: false
  method: generated
  name: DataDome Finops
  primary_unit: ''
  service_category: API
  slug: datadome-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/datadome.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.datadome.co over HTTP.
  name: DataDome MCP Server
  slug: datadome
modified: '2026-05-23'
name: DataDome
nav: Providers
network: true
overview: 'DataDome publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Account API, AccountProtect API, Endpoints API, and 14 more. Tagged areas include Bot Mitigation, Fraud Prevention, Account Protection, Ad Fraud, and DDoS.


  The DataDome catalog on APIs.io includes 1 Spectral governance ruleset.


  DataDome''s developer surface includes authentication, documentation, API reference, engineering blog, status page, and 12 more developer resources.'
plans:
- name: DataDome Plans Pricing
  plan_count: 1
  slug: datadome-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 2
  name: DataDome Rate Limits
  slug: datadome-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: DataDome API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: datadome-rules
score:
  band: emerging
  composite: 26.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.13
  coverage:
    artifact_dirs: 19
    catalog_earned: 40.5
    catalog_earned_first_party: 0.0
    catalog_gap: 74.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 49.0
    developer_ergonomics: 25.6
    discoverability: 66.7
    operational_transparency: 9.5
  previous_composite: 26.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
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
    score: 0.0
screenshot: https://apis.io/screenshots/datadome/datadome-2026-06-20T175642.png
security:
- kind: authentication
  name: DataDome Authentication
  slug: datadome-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: DataDome Domain Security
  slug: datadome-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: datadome
tags:
- Bot Mitigation
- Fraud Prevention
- Account Protection
- Ad Fraud
- DDoS
- Real-Time
- Edge Security
- Application Security
- Agentic Trust
website: https://datadome.co/
---
