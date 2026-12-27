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
  dimensions:
    agent_card: false
    agent_skills: documented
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
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 0
  name: Mercura Agentic Access
  operation_count: 53
  slug: mercura-agentic-access
  summary_line: 53 operations · 21 acting
api_count: 1
apis:
- baseURL: https://prod-euapi.mercura.ai/api/public/v1
  baseurl_source: declared
  description: '**Accessories** link a source article to accessory articles that are fitted or ordered alongside it — an optional add-on, or a mandatory part. Pushing them lets Mercura suggest the right accessories w'
  name: Mercura Accessories API
  slug: mercura-accessories-api
- baseURL: https://prod-euapi.mercura.ai/api/public/v1
  baseurl_source: declared
  description: '**Alternatives** link a source article to substitute articles a customer could accept in its place. Pushing them lets Mercura offer a valid alternative when the requested article is unavailable or les'
  name: Mercura Alternatives API
  slug: mercura-alternatives-api
- baseURL: https://prod-euapi.mercura.ai/api/public/v1
  baseurl_source: declared
  description: 'An **Article** is one row in your sales catalogue: a thing you sell, keyed by the `article_number` you assign in your source system. Articles are the most important resource in this API — Mercura matc'
  name: Mercura Articles API
  slug: mercura-articles-api
- baseURL: https://prod-euapi.mercura.ai/api/public/v1
  baseurl_source: declared
  description: A **Contact** (Ansprechpartner) is a person attached to exactly one business partner — a customer or a supplier. Contacts are managed via a single top-level resource so that adding or updating a conta
  name: Mercura Contacts API
  slug: mercura-contacts-api
- baseURL: https://prod-euapi.mercura.ai/api/public/v1
  baseurl_source: declared
  description: 'Your organisation''s **custom fields** are the extra columns your Mercura administrator defines under Settings → Custom Columns, per kind of record (customers, suppliers, contacts, projects, requests, '
  name: Mercura Custom Fields API
  slug: mercura-custom-fields-api
- baseURL: https://prod-euapi.mercura.ai/api/public/v1
  baseurl_source: declared
  description: '**Customer article numbers** map the number one of your customers uses for an article on their orders (`customer_article_number`) to your own `article_number`. When an order arrives that cites the cus'
  name: Mercura Customer Article Numbers API
  slug: mercura-customer-article-numbers-api
- baseURL: https://prod-euapi.mercura.ai/api/public/v1
  baseurl_source: declared
  description: A **Customer** is one of your B2B accounts — the party that sends you the LVs Mercura processes. Each customer is keyed by the `customer_id` you assign in your source system. Address is sent as an `ad
  name: Mercura Customers API
  slug: mercura-customers-api
- baseURL: https://prod-euapi.mercura.ai/api/public/v1
  baseurl_source: declared
  description: A **Job** is the asynchronous unit of work behind every bulk write in this API. When you `POST /articles`, `POST /customers`, or `POST /suppliers`, Mercura validates the payload, persists an `ImportRu
  name: Mercura Jobs API
  slug: mercura-jobs-api
- baseURL: https://prod-euapi.mercura.ai/api/public/v1
  baseurl_source: declared
  description: 'An **order** is an incoming purchase order (Bestellung): a customer places a firm order and Mercura extracts the order metadata, matches the line items against your article catalogue, and prepares it '
  name: Mercura Orders API
  slug: mercura-orders-api
- baseURL: https://prod-euapi.mercura.ai/api/public/v1
  baseurl_source: declared
  description: A **Project** is the real-world construction project (or business opportunity) an incoming request belongs to. Multiple requests — a tender, its follow-up amendments, later related orders — usually ro
  name: Mercura Projects API
  slug: mercura-projects-api
- baseURL: https://prod-euapi.mercura.ai/api/public/v1
  baseurl_source: declared
  description: 'Read-only reporting over Mercura''s processing outcomes. The statistics resource exposes the **raw data** behind the in-app *Exported requests overview* dashboard so you can build your own reporting — '
  name: Mercura Statistics API
  slug: mercura-statistics-api
- baseURL: https://prod-euapi.mercura.ai/api/public/v1
  baseurl_source: declared
  description: '**Successors** mark the article that replaces a discontinued one (`source_article_number` → `successor_article_number`). Pushing them lets Mercura retarget demand for a phased-out article onto its cur'
  name: Mercura Successors API
  slug: mercura-successors-api
- baseURL: https://prod-euapi.mercura.ai/api/public/v1
  baseurl_source: declared
  description: A **supplier request** (*Werksanfrage*) is an outbound RFQ you send to one of your suppliers to price a set of positions from a tender (or a project). Where a `tender` is the demand coming *in* from y
  name: Mercura Supplier Requests API
  slug: mercura-supplier-requests-api
- baseURL: https://prod-euapi.mercura.ai/api/public/v1
  baseurl_source: declared
  description: A **Supplier** is one of the vendors behind your article catalogue — who you buy from. Each supplier is keyed by the `supplier_id` you assign in your source system. Mercura uses supplier data when sou
  name: Mercura Suppliers API
  slug: mercura-suppliers-api
- baseURL: https://prod-euapi.mercura.ai/api/public/v1
  baseurl_source: declared
  description: 'A **tender** is an incoming LV (Leistungsverzeichnis / bill of quantities) or RFQ: the customer demand Mercura matches against your article catalogue and prices into an offer. Tenders are one of the t'
  name: Mercura Tenders API
  slug: mercura-tenders-api
- baseURL: https://prod-euapi.mercura.ai/api/public/v1
  baseurl_source: declared
  description: '**Unit conversions** map an alternative unit to an article''s base unit via a `numerator` / `denominator` ratio — for example a carton of 6 pieces is `alternative_unit = "CTN", numerator = 6, denominat'
  name: Mercura Unit Conversions API
  slug: mercura-unit-conversions-api
- baseURL: https://prod-euapi.mercura.ai/api/public/v1
  baseurl_source: declared
  description: An **upload** lets you send a file straight to Mercura's file storage and then name it by ID in the call that uses it, instead of putting the file into that call's body. Use it for large files or when
  name: Mercura Uploads API
  slug: mercura-uploads-api
- baseURL: https://prod-euapi.mercura.ai/api/public/v1
  baseurl_source: declared
  description: A **User** is a member of your Mercura organisation (a Sachbearbeiter) — the person who works a request and is named as its responsible user. This is distinct from the business-partner resources (`cus
  name: Mercura Users API
  slug: mercura-users-api
- baseURL: https://prod-euapi.mercura.ai/api/public/v1
  baseurl_source: declared
  description: '**Webhooks** are how Mercura tells your system that something happened without you having to poll. Instead of asking `GET /jobs/{job_id}` every few seconds, you register an HTTPS endpoint once and Mer'
  name: Mercura Webhooks API
  slug: mercura-webhooks-api
artifact_total: 33
common:
- group: agent
  href: https://artifacts.apis.io/mercura/agentic-access/mercura-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mercura-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/mercura/rules/mercura-rules.yml
  title: ''
  type: Spectral
  url: rules/mercura-rules.yml
- group: design
  href: https://artifacts.apis.io/mercura/json-ld/mercura-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mercura-context.jsonld
- group: design
  href: https://artifacts.apis.io/mercura/vocabulary/mercura-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mercura-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mercura/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mercura/data-model/mercura-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mercura-data-model.yml
- group: design
  href: https://artifacts.apis.io/mercura/conventions/mercura-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/mercura-conventions.yml
- group: design
  href: https://artifacts.apis.io/mercura/conventions/mercura-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mercura-conventions.yml
- group: auth
  href: https://artifacts.apis.io/mercura/authentication/mercura-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mercura-authentication.yml
- group: design
  href: https://artifacts.apis.io/mercura/lifecycle/mercura-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mercura-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mercura/errors/mercura-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mercura-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mercura/conformance/mercura-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mercura-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mercura/llms/mercura-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mercura-llms.txt
- group: other
  href: https://artifacts.apis.io/mercura/hosts/mercura-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mercura-hosts.yml
- group: other
  href: https://artifacts.apis.io/mercura/vendors/mercura-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mercura-vendors.yml
- group: auth
  href: https://artifacts.apis.io/mercura/security/mercura-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mercura-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mercura.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mercura.ai/openapi
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.mercura.ai/openapi/section/quickstart
- group: company
  title: ''
  type: Blog
  url: https://mercura.ai/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mercura.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mercura.ai/terms
created: '2026-12-21'
description: Mercura is an AI-driven platform that automates quote and order processing for technical distributors and manufacturers. It reads incoming requests, matches each line item to the correct product, and generates ERP‑ready quotes and orders, streamlining sales workflows and reducing turnaround time. The solution supports complex product catalogs, integrates with ERP systems, and offers features such as material takeoff, parser tools, and compliance with ISO 27001 and SOC 2 standards.
image: https://framerusercontent.com/assets/VXGTFNjaLCvztpRoWdbFr6Y.png
json_schemas:
- name: BulkArticlesIn
  property_count: 4
  slug: mercura-bulk-articles-in
- name: PublicArticleOut
  property_count: 21
  slug: mercura-public-article-out
- name: PublicOrderOut
  property_count: 16
  slug: mercura-public-order-out
- name: PublicProjectOut
  property_count: 16
  slug: mercura-public-project-out
- name: PublicTenderOut
  property_count: 23
  slug: mercura-public-tender-out
- name: PublicTenderUpdate
  property_count: 24
  slug: mercura-public-tender-update
jsonld:
- class_count: 120
  name: Mercura Context
  property_count: 228
  slug: mercura-context
layout: provider
modified: '2026-12-21'
name: Mercura
nav: Providers
network: true
overview: 'Mercura publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Accessories API, Alternatives API, Articles API, and 16 more. Tagged areas include Quote Automation, Order Processing, Inside Sales, ERP Integration, and Technical Wholesale.


  The Mercura catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Mercura''s developer surface includes authentication, documentation, getting-started guide, engineering blog, and 18 more developer resources.'
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Mercura API Rules
  rule_count: 64
  severity_counts:
    error: 50
    hint: 0
    info: 4
    warn: 10
  slug: mercura-rules
score:
  band: developing
  composite: 44.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 39.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.57
  coverage:
    artifact_dirs: 23
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 74.9
    developer_ergonomics: 36.6
    discoverability: 73.2
    operational_transparency: 0.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 19
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 50.0
security:
- kind: authentication
  name: Mercura Authentication
  slug: mercura-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Mercura Domain Security
  slug: mercura-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: mercura-acknowledge-project
  slug: mercura-acknowledge-project
  url: https://artifacts.apis.io/mercura/skills/mercura-acknowledge-project.md
- name: mercura-create-and-retrieve-order
  slug: mercura-create-and-retrieve-order
  url: https://artifacts.apis.io/mercura/skills/mercura-create-and-retrieve-order.md
- name: mercura-suppliers-bulk-upsert-and-retrieve
  slug: mercura-suppliers-bulk-upsert-and-retrieve
  url: https://artifacts.apis.io/mercura/skills/mercura-suppliers-bulk-upsert-and-retrieve.md
slug: mercura
tags:
- Quote Automation
- Order Processing
- Inside Sales
- ERP Integration
- Technical Wholesale
- Distributor
- Manufacturer
website: https://www.mercura.ai
---
