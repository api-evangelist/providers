---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 58.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 46
  human_in_the_loop: 0
  name: Smartling Agentic Access
  operation_count: 109
  slug: smartling-agentic-access
  summary_line: 109 operations · 46 acting
api_count: 1
apis:
- description: Smartling's REST API for the translation management platform. Resource groups include Authentication, Accounts, Projects, Source Files, Strings, Translations, Jobs, Glossary, Issues, Quality Checks, M
  name: Smartling REST API
  slug: api-v2
- baseURL: https://api.smartling.com
  baseurl_source: declared
  description: Each client within Smartling is given their own account with a designated `accountUid`. Within each account is any number of projects. All files, content, and jobs are tied to a particular project. Th
  name: Smartling Account & Projects API
  slug: smartling-account-projects-api
- baseURL: https://api.smartling.com
  baseurl_source: declared
  description: 'The Attachments API allows for file attachment upload, download and checking linked attachments for an entity. Attachment entities can be from three domains: strings, jobs or issues. Each entity is re'
  name: Smartling Attachments API
  slug: smartling-attachments-api
- baseURL: https://api.smartling.com
  baseurl_source: declared
  description: Smartling uses OAuth2 for [authentication](https://help.smartling.com/hc/en-us/articles/1260805176849). To access the Smartling APIs, you'll first need to authenticate with your user identifier and us
  name: Smartling Authentication API
  slug: smartling-authentication-api
- baseURL: https://api.smartling.com
  baseurl_source: declared
  description: The Content Search API allows you to search for strings within a Smartling project. You can filter by string text, hashcode, namespace, or any combination of available filters.
  name: Smartling Content Search API
  slug: smartling-content-search-api
- baseURL: https://api.smartling.com
  baseurl_source: declared
  description: '[Visual context](https://help.smartling.com/hc/en-us/articles/360057484273) helps Translators make linguistic, layout, and spacing decisions based on where strings appear in your mobile or desktop app'
  name: Smartling Context API
  slug: smartling-context-api
- baseURL: https://api.smartling.com
  baseurl_source: declared
  description: The Estimates API from Smartling — 6 operation(s) for estimates.
  name: Smartling Estimates API
  slug: smartling-estimates-api
- baseURL: https://api.smartling.com
  baseurl_source: declared
  description: 'Files are typically how you can exchange your content with Smartling to get translations. Smartling supports a wide variety of [file types](https://help.smartling.com/hc/en-us/articles/360007998893). '
  name: Smartling Files API
  slug: smartling-files-api
- baseURL: https://api.smartling.com
  baseurl_source: declared
  description: The GDN url management API from Smartling — 4 operation(s) for gdn url management.
  name: Smartling GDN url management API
  slug: smartling-gdn-url-management-api
- baseURL: https://api.smartling.com
  baseurl_source: declared
  description: A Smartling project (such as a mobile, web, files, or connector project) may contain one or more [jobs](https://help.smartling.com/hc/en-us/articles/1260805481390). You may have multiple projects, eac
  name: Smartling Jobs API
  slug: smartling-jobs-api
- baseURL: https://api.smartling.com
  baseurl_source: declared
  description: The Language Detection API from Smartling — 1 operation(s) for language detection.
  name: Smartling Language Detection API
  slug: smartling-language-detection-api
- baseURL: https://api.smartling.com
  baseurl_source: declared
  description: Locales are the language and country pairs that are used to identify the source content and the desired target locale for your translated content.
  name: Smartling Locales API
  slug: smartling-locales-api
- baseURL: https://api.smartling.com
  baseurl_source: declared
  description: The Smartling platform offers state-of-the-art [Machine Translation capabilities](https://www.smartling.com/software/neural-machine-translation-hub/) through its synchronous account-level Machine Tran
  name: Smartling Machine Translation (MT) API
  slug: smartling-machine-translation-mt-api
- baseURL: https://api.smartling.com
  baseurl_source: declared
  description: Smartling users, who process and translate content with the Smartling platform.
  name: Smartling People API
  slug: smartling-people-api
- baseURL: https://api.smartling.com
  baseurl_source: declared
  description: The Reports API allows to request various reports available on Smartling platform and specify additional filtering criteria to narrow down data returned by the reports.
  name: Smartling Reports API
  slug: smartling-reports-api
- baseURL: https://api.smartling.com
  baseurl_source: declared
  description: A string is a piece of translation. Based on the source content, strings can be parsed differently. A string is then broken down further, into one or more segments. The Strings API allows you to direc
  name: Smartling Strings API
  slug: smartling-strings-api
- baseURL: https://api.smartling.com
  baseurl_source: declared
  description: Tags can help you manage your strings. The Tags API allows you to add/remove string tags, and search for tags in a project.
  name: Smartling Tags API
  slug: smartling-tags-api
- baseURL: https://api.smartling.com
  baseurl_source: declared
  description: The Vendors API is for Language Service Providers to view work that's available in Smartling.
  name: Smartling Vendors API
  slug: smartling-vendors-api
- baseURL: https://api.smartling.com
  baseurl_source: declared
  description: The Workflow Assignment API handles workflow step assignments for non agency users.
  name: Smartling Workflow Assignment API
  slug: smartling-workflow-assignment-api
artifact_total: 46
collections:
- collection_type: open
  name: Smartling REST API Reference Account & Projects API
  slug: open-smartling-account-projects-api
- collection_type: open
  name: Smartling REST API Reference Account & Projects Attachments API
  slug: open-smartling-attachments-api
- collection_type: open
  name: Smartling REST API Reference Account & Projects Authentication API
  slug: open-smartling-authentication-api
- collection_type: open
  name: Smartling REST API Reference Account & Projects Content Search API
  slug: open-smartling-content-search-api
- collection_type: open
  name: Smartling REST API Reference Account & Projects Context API
  slug: open-smartling-context-api
- collection_type: open
  name: Smartling REST API Reference Account & Projects Estimates API
  slug: open-smartling-estimates-api
- collection_type: open
  name: Smartling REST API Reference Account & Projects Files API
  slug: open-smartling-files-api
- collection_type: open
  name: Smartling REST API Reference Account & Projects GDN url management API
  slug: open-smartling-gdn-url-management-api
- collection_type: open
  name: Smartling REST API Reference Account & Projects Jobs API
  slug: open-smartling-jobs-api
- collection_type: open
  name: Smartling REST API Reference Account & Projects Language Detection API
  slug: open-smartling-language-detection-api
- collection_type: open
  name: Smartling REST API Reference Account & Projects Locales API
  slug: open-smartling-locales-api
- collection_type: open
  name: Smartling REST API Reference Account & Projects Machine Translation (MT) API
  slug: open-smartling-machine-translation-mt-api
- collection_type: open
  name: Smartling REST API Reference Account & Projects People API
  slug: open-smartling-people-api
- collection_type: open
  name: Smartling REST API Reference Account & Projects Reports API
  slug: open-smartling-reports-api
- collection_type: open
  name: Smartling REST API Reference Account & Projects Strings API
  slug: open-smartling-strings-api
- collection_type: open
  name: Smartling REST API Reference Account & Projects Tags API
  slug: open-smartling-tags-api
- collection_type: open
  name: Smartling REST API Reference Account & Projects Vendors API
  slug: open-smartling-vendors-api
- collection_type: open
  name: Smartling REST API Reference Account & Projects Workflow Assignment API
  slug: open-smartling-workflow-assignment-api
- collection_type: open
  name: Smartling REST API Reference
  slug: open-smartling
common:
- group: agent
  href: https://artifacts.apis.io/smartling/agentic-access/smartling-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/smartling-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/smartling/security/smartling-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/smartling-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/smartling/security/smartling-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smartling-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.smartling.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api-reference.smartling.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.smartling.com/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/Smartling
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/smartling
- group: commercial
  href: https://artifacts.apis.io/smartling/plans/smartling-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/smartling-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/smartling/rate-limits/smartling-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/smartling-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/smartling/finops/smartling-finops.yml
  title: ''
  type: FinOps
  url: finops/smartling-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.smartling.com/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/smartling/compliance/smartling-compliance.yml
  title: ''
  type: Attestations
  url: compliance/smartling-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/smartling/wordpress-localization-plugin
created: '2026-05-23'
description: Smartling is an enterprise translation management platform combining a cloud-based TMS, LinguisticAI, and neural machine translation. The Smartling REST API at api.smartling.com exposes authentication, accounts, projects, source files, strings, translations, jobs, glossary, issues, quality checks, MT, and reports. Authentication uses an OAuth-style userIdentifier + secret pair that returns a short-lived bearer access token (~5-10 minute TTL) with a refresh token.
finops:
- has_sources: false
  method: generated
  name: Smartling Finops
  primary_unit: ''
  service_category: API
  slug: smartling-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/smartling.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.smartling.com over HTTP.
  name: Smartling MCP Server
  slug: smartling
modified: '2026-05-23'
name: Smartling
nav: Providers
network: true
overview: 'Smartling publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Account & Projects API, Attachments API, Authentication API, and 16 more. Tagged areas include Localization, Translation, TMS, LinguisticAI, and Neural MT.


  The Smartling catalog on APIs.io includes 1 Spectral governance ruleset.


  Smartling''s developer surface includes documentation, GitHub presence, engineering blog, and 11 more developer resources.'
plans:
- name: Smartling Plans Pricing
  plan_count: 1
  slug: smartling-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 2
  name: Smartling Rate Limits
  slug: smartling-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Smartling API Rules
  rule_count: 59
  severity_counts:
    error: 37
    hint: 0
    info: 5
    warn: 17
  slug: smartling-rules
score:
  band: thin
  composite: 37.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 37.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.33
  coverage:
    artifact_dirs: 19
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 13.6
    contract_quality: 53.7
    developer_ergonomics: 52.8
    discoverability: 75.0
    operational_transparency: 9.5
  previous_composite: 37.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 18
    mcp: first-party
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
    score: 11.1
screenshot: https://apis.io/screenshots/smartling/smartling-2026-06-20T194043.png
security:
- kind: domain-security
  name: Smartling Domain Security
  slug: smartling-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Smartling Trust Center
  slug: smartling-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
slug: smartling
tags:
- Localization
- Translation
- TMS
- LinguisticAI
- Neural MT
- Enterprise
- REST
website: https://www.smartling.com/
---
