---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: documented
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
  score: 41.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 192
  human_in_the_loop: 6
  name: Skilljar Agentic Access
  operation_count: 340
  slug: skilljar-agentic-access
  summary_line: 340 operations · 192 acting · 6 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.skilljar.com/v1/
  baseurl_source: declared
  description: The Assets API from Skilljar — 2 operation(s) for assets.
  name: Skilljar Assets API
  phrasing_intents:
  - id: assets_list
    intent: List all assets
    question: What assets have I uploaded to Skilljar?
  - id: assets_create
    intent: Upload a file asset
    question: How do I upload a file so students can download it?
  - id: assets_retrieve
    intent: Get an asset's details and download link
    question: How do I get a download link for an asset?
  - id: assets_destroy
    intent: Delete an asset
    question: How do I permanently delete an asset?
  phrasing_ops: 4
  slug: skilljar-assets-api
- baseURL: https://api.skilljar.com/v1/
  baseurl_source: declared
  description: The Courses API from Skilljar — 2 operation(s) for courses.
  name: Skilljar Courses API
  phrasing_intents:
  - id: courses_list
    intent: List courses
    question: Which courses exist in my organization?
  - id: courses_create
    intent: Create a course
    question: How do I create a new course with a short description and sequential navigation?
  - id: courses_retrieve
    intent: Get a course
    question: What are the details of one course?
  - id: courses_update
    intent: Replace a course's details
    question: How do I overwrite a course's title and description in full?
  - id: courses_partial_update
    intent: Change some course fields
    question: Can I rename a course without touching its other fields?
  - id: courses_destroy
    intent: Delete a course and its drafts
    question: How do I permanently delete a course and all of its draft versions?
  phrasing_ops: 6
  slug: skilljar-courses-api
- baseURL: https://api.skilljar.com/v1/
  baseurl_source: declared
  description: The Courses > Labels API from Skilljar — 2 operation(s) for courses > labels.
  name: Skilljar Courses > Labels API
  phrasing_intents:
  - id: courses_labels_list
    intent: List labels on a course
    question: Which labels are attached to a course?
  - id: courses_labels_create
    intent: Label a course
    question: How do I tag a course with a label?
  - id: courses_labels_retrieve
    intent: Get a course label association
    question: What does a specific label on a course mean?
  - id: courses_labels_destroy
    intent: Remove a label from a course
    question: How do I unlabel a course?
  phrasing_ops: 4
  slug: skilljar-courses-labels-api
- baseURL: https://api.skilljar.com/v1/
  baseurl_source: declared
  description: The Courses > Lessons API from Skilljar — 2 operation(s) for courses > lessons.
  name: Skilljar Courses > Lessons API
  phrasing_intents:
  - id: lessons_list
    intent: List the lessons in a course
    question: What lessons are in a course?
  - id: lessons_create
    intent: Add a lesson to a course
    question: How do I add a new lesson to a course?
  - id: lessons_retrieve
    intent: Get a lesson's details
    question: What content and metadata does a lesson have?
  - id: lessons_update
    intent: Replace a lesson's details
    question: Can I overwrite a lesson's title and content in one call?
  - id: lessons_partial_update
    intent: Change selected fields of a lesson
    question: Can I change just a lesson's title or duration without resending everything?
  - id: lessons_destroy
    intent: Delete a lesson from a course
    question: Can I permanently remove a lesson from a course?
  phrasing_ops: 6
  slug: skilljar-courses-lessons-api
- baseURL: https://api.skilljar.com/v1/
  baseurl_source: declared
  description: The Domains > Access Codes > Codes API from Skilljar — 2 operation(s) for domains > access codes > codes.
  name: Skilljar Domains > Access Codes > Codes API
  phrasing_intents:
  - id: domains_access_code_pools_access_codes_list
    intent: List access codes in a pool
    question: Which access codes are in a given pool?
  - id: domains_access_code_pools_access_codes_create
    intent: Create an access code in a pool
    question: How do I add a new access code to a pool?
  - id: domains_access_code_pools_access_codes_retrieve
    intent: Get an access code
    question: What are the usage limits and status of one access code?
  - id: domains_access_code_pools_access_codes_update
    intent: Update an access code on a code pool
    question: Can I deactivate an access code without deleting it?
  - id: domains_access_code_pools_access_codes_partial_update
    intent: Partially update an access code
    question: Can I change just the duration of an access code I already created?
  - id: domains_access_code_pools_access_codes_destroy
    intent: Delete an access code
    question: How do I permanently remove an access code from a pool?
  phrasing_ops: 6
  slug: skilljar-domains-access-codes-codes-api
- baseURL: https://api.skilljar.com/v1/
  baseurl_source: declared
  description: The Domains > Access Codes > Pools API from Skilljar — 2 operation(s) for domains > access codes > pools.
  name: Skilljar Domains > Access Codes > Pools API
  phrasing_intents:
  - id: domains_access_code_pools_list
    intent: List access code pools
    question: Which access code pools exist for a domain?
  - id: domains_access_code_pools_create
    intent: Create an access code pool
    question: How do I create a pool of access codes for a domain?
  - id: domains_access_code_pools_retrieve
    intent: Get an access code pool
    question: What are the details of one access code pool?
  - id: domains_access_code_pools_update
    intent: Replace an access code pool
    question: How do I replace all the properties of an access code pool?
  - id: domains_access_code_pools_partial_update
    intent: Update an access code pool
    question: Can I deactivate an access code pool without replacing it?
  - id: domains_access_code_pools_destroy
    intent: Delete an access code pool
    question: How do I permanently delete an access code pool?
  phrasing_ops: 6
  slug: skilljar-domains-access-codes-pools-api
- baseURL: https://api.skilljar.com/v1/
  baseurl_source: declared
  description: The Domains API from Skilljar — 4 operation(s) for domains.
  name: Skilljar Domains API
  phrasing_intents:
  - id: domains_list
    intent: List domains
    question: Which domains exist in my organization?
  - id: domains_retrieve
    intent: Get a domain
    question: What access settings and catalog title does one domain have?
  - id: domains_update
    intent: Update a domain (PUT)
    question: How do I change a domain's catalog title with a full PUT update?
  - id: domains_partial_update
    intent: Partially update a domain
    question: Can I make a PATCH change to just a domain's access code message?
  - id: domains_catalog_pages_visibility_overrides_list
    intent: List page visibility overrides
    question: Which student groups can see a particular catalog page?
  - id: domains_catalog_pages_visibility_overrides_create
    intent: Override a page's visibility for a group
    question: How do I make a student group see a catalog page they would otherwise be hidden from?
  - id: domains_catalog_pages_visibility_overrides_retrieve
    intent: Get a page visibility override
    question: Is a specific student group allowed to see a catalog page?
  - id: domains_catalog_pages_visibility_overrides_destroy
    intent: Remove a page visibility override
    question: How do I stop a student group from seeing a catalog page?
  phrasing_ops: 8
  slug: skilljar-domains-api
- baseURL: https://api.skilljar.com/v1/
  baseurl_source: declared
  description: The Domains > Catalog Page > Page Items (Classic) API from Skilljar — 2 operation(s) for domains > catalog page > page items (classic).
  name: Skilljar Domains > Catalog Page > Page Items (Classic) API
  phrasing_intents:
  - id: domains_catalog_pages_classic_page_items_list
    intent: List items on a classic catalog page
    question: What items are on a classic Skilljar catalog page?
  - id: domains_catalog_pages_classic_page_items_create
    intent: Add an item to a classic catalog page
    question: How do I add a course or plan to a classic catalog page?
  - id: domains_catalog_pages_classic_page_items_retrieve
    intent: Get one item on a classic catalog page
    question: How do I see the details of one item on a classic catalog page?
  - id: domains_catalog_pages_classic_page_items_update
    intent: Replace a classic catalog page item's order
    question: How do I reorder a single item on a classic catalog page?
  - id: domains_catalog_pages_classic_page_items_partial_update
    intent: Change a classic catalog page item's order
    question: Can I move just one item on a classic catalog page without resending the others?
  - id: domains_catalog_pages_classic_page_items_destroy
    intent: Delete an item from a classic catalog page
    question: How do I remove an item from a classic catalog page?
  phrasing_ops: 6
  slug: skilljar-domains-catalog-page-page-items-classic-api
- baseURL: https://api.skilljar.com/v1/
  baseurl_source: declared
  description: The Domains > Catalog Pages API from Skilljar — 2 operation(s) for domains > catalog pages.
  name: Skilljar Domains > Catalog Pages API
  phrasing_intents:
  - id: domains_catalog_pages_list
    intent: List catalog pages in a domain
    question: What catalog pages exist on my Skilljar domain?
  - id: domains_catalog_pages_create
    intent: Create a catalog page
    question: How do I add a new catalog page to my domain?
  - id: domains_catalog_pages_retrieve
    intent: Get a catalog page
    question: What title and layout does a specific catalog page have?
  - id: domains_catalog_pages_update
    intent: Replace a catalog page's settings
    question: How do I overwrite a catalog page's layout and search settings?
  - id: domains_catalog_pages_partial_update
    intent: Hide or rename a catalog page
    question: Can I hide a catalog page without deleting it?
  - id: domains_catalog_pages_destroy
    intent: Delete a catalog page
    question: How do I remove a catalog page from my domain?
  phrasing_ops: 6
  slug: skilljar-domains-catalog-pages-api
- baseURL: https://api.skilljar.com/v1/
  baseurl_source: declared
  description: The Domains > Catalog Pages (Builder) > Component Content Block API from Skilljar — 1 operation(s) for domains > catalog pages (builder) > component content block.
  name: Skilljar Domains > Catalog Pages (Builder) > Component Content Block API
  phrasing_intents:
  - id: domains_catalog_pages_component_content_blocks_retrieve
    intent: Get a content block on a catalog page
    question: What does a particular content block on my catalog page contain?
  - id: domains_catalog_pages_component_content_blocks_update
    intent: Replace a catalog page content block
    question: How do I overwrite the whole content of a catalog page block?
  - id: domains_catalog_pages_component_content_blocks_partial_update
    intent: Change part of a catalog page content block
    question: Can I change just the header text of a catalog page block?
  phrasing_ops: 3
  slug: skilljar-domains-catalog-pages-builder-component-content-block-api
- baseURL: https://api.skilljar.com/v1/
  baseurl_source: declared
  description: The Domains > Catalog Pages (Builder) > Content Blocks API from Skilljar — 2 operation(s) for domains > catalog pages (builder) > content blocks.
  name: Skilljar Domains > Catalog Pages (Builder) > Content Blocks API
  phrasing_intents:
  - id: domains_catalog_pages_content_blocks_list
    intent: List content blocks on a builder catalog page
    question: What content blocks are on a builder catalog page?
  - id: domains_catalog_pages_content_blocks_create
    intent: Add a content block to a catalog page
    question: How do I add an HTML or hero block to a catalog page?
  - id: domains_catalog_pages_content_blocks_retrieve
    intent: Get a content block on a catalog page
    question: What type and order is a specific block on a catalog page?
  - id: domains_catalog_pages_content_blocks_update
    intent: Reorder a content block on a catalog page
    question: How do I move a block to a different position on a catalog page?
  - id: domains_catalog_pages_content_blocks_partial_update
    intent: Reorder a block on a catalog page
    question: Can I move a block to a new position without resending the rest of it?
  - id: domains_catalog_pages_content_blocks_destroy
    intent: Delete a content block from a catalog page
    question: How do I remove a block from a catalog page?
  phrasing_ops: 6
  slug: skilljar-domains-catalog-pages-builder-content-blocks-api
- baseURL: https://api.skilljar.com/v1/
  baseurl_source: declared
  description: The Domains > Catalog Pages (Builder) > HTML Content Blocks API from Skilljar — 1 operation(s) for domains > catalog pages (builder) > html content blocks.
  name: Skilljar Domains > Catalog Pages (Builder) > HTML Content Blocks API
  phrasing_intents:
  - id: domains_catalog_pages_html_content_blocks_retrieve
    intent: Get an HTML content block on a catalog page
    question: What HTML is in a content block on my builder catalog page?
  - id: domains_catalog_pages_html_content_blocks_update
    intent: Replace the HTML of a catalog page block
    question: How do I overwrite the HTML of a content block on a catalog page?
  - id: domains_catalog_pages_html_content_blocks_partial_update
    intent: Edit part of a catalog page block's HTML
    question: Can I change just part of a catalog page block's HTML without resending everything?
  phrasing_ops: 3
  slug: skilljar-domains-catalog-pages-builder-html-content-blocks-api
- baseURL: https://api.skilljar.com/v1/
  baseurl_source: declared
  description: The Domains > Catalog Pages (Builder) > Tile Containers API from Skilljar — 1 operation(s) for domains > catalog pages (builder) > tile containers.
  name: Skilljar Domains > Catalog Pages (Builder) > Tile Containers API
  phrasing_intents:
  - id: domains_catalog_pages_tile_container_content_blocks_retrieve
    intent: Get a tile container block
    question: How do I read the header text of a tile container on a catalog page?
  - id: domains_catalog_pages_tile_container_content_blocks_update
    intent: Replace a tile container block
    question: How do I overwrite the whole header text of a tile container block?
  - id: domains_catalog_pages_tile_container_content_blocks_partial_update
    intent: Change part of a tile container block
    question: Can I change just the subtext of a tile container block?
  phrasing_ops: 3
  slug: skilljar-domains-catalog-pages-builder-tile-containers-api
- baseURL: https://api.skilljar.com/v1/
  baseurl_source: declared
  description: The Domains > Catalog Pages (Builder) > Tile Containers > Tile Items API from Skilljar — 2 operation(s) for domains > catalog pages (builder) > tile containers > tile items.
  name: Skilljar Domains > Catalog Pages (Builder) > Tile Containers > Tile Items API
  phrasing_intents:
  - id: domains_catalog_pages_tile_container_content_blocks_items_list
    intent: List items in a catalog tile container
    question: What items are in a tile container on a builder catalog page?
  - id: domains_catalog_pages_tile_container_content_blocks_items_create
    intent: Add a tile to a catalog page content block
    question: How do I add a course or plan to a tile container on a catalog page?
  - id: domains_catalog_pages_tile_container_content_blocks_items_retrieve
    intent: Get one tile from a catalog page content block
    question: What does a single tile in a catalog page container contain?
  - id: domains_catalog_pages_tile_container_content_blocks_items_update
    intent: Reorder an item in a page's layout block
    question: How do I change the sequence of an item inside a tile container content block?
  - id: domains_catalog_pages_tile_container_content_blocks_items_partial_update
    intent: Patch the order of one tile item
    question: Is there a partial update that only changes the order of a single tile in a catalog page container?
  - id: domains_catalog_pages_tile_container_content_blocks_items_destroy
    intent: Remove a tile from a catalog page content block
    question: How do I remove a tile from a catalog page container?
  phrasing_ops: 6
  slug: skilljar-domains-catalog-pages-builder-tile-containers-tile-items-api
- baseURL: https://api.skilljar.com/v1/
  baseurl_source: declared
  description: The Domains > Catalog Pages > Tags API from Skilljar — 2 operation(s) for domains > catalog pages > tags.
  name: Skilljar Domains > Catalog Pages > Tags API
  phrasing_intents:
  - id: domains_catalog_pages_tags_list
    intent: List tags on a catalog page
    question: Which tags are attached to a catalog page?
  - id: domains_catalog_pages_tags_create
    intent: Add a tag to a catalog page
    question: How do I tag a catalog page with a new tag?
  - id: domains_catalog_pages_tags_retrieve
    intent: Get a tag on a catalog page
    question: What are the details of one tag on a catalog page?
  - id: domains_catalog_pages_tags_destroy
    intent: Remove a tag from a catalog page
    question: How do I remove a tag from a catalog page?
  phrasing_ops: 4
  slug: skilljar-domains-catalog-pages-tags-api
- baseURL: https://api.skilljar.com/v1/
  baseurl_source: declared
  description: The Domains > Course Series API from Skilljar — 2 operation(s) for domains > course series.
  name: Skilljar Domains > Course Series API
  phrasing_intents:
  - id: domains_course_series_list
    intent: List course series in a domain
    question: What course series exist in my Skilljar domain?
  - id: domains_course_series_retrieve
    intent: Get a course series
    question: What offers and published courses are in a course series?
  phrasing_ops: 2
  slug: skilljar-domains-course-series-api
- baseURL: https://api.skilljar.com/v1/
  baseurl_source: declared
  description: The Domains > Course Series > Published Courses API from Skilljar — 1 operation(s) for domains > course series > published courses.
  name: Skilljar Domains > Course Series > Published Courses API
  phrasing_intents:
  - id: domains_course_series_published_courses_list
    intent: List published courses in a course series
    question: Which courses are published in a course series for my domain?
  phrasing_ops: 1
  slug: skilljar-domains-course-series-published-courses-api
- baseURL: https://api.skilljar.com/v1/
  baseurl_source: declared
  description: The Domains > Manager Access API from Skilljar — 1 operation(s) for domains > manager access.
  name: Skilljar Domains > Manager Access API
  phrasing_intents:
  - id: domains_users_manager_access_update
    intent: Grant student manager access to a user
    question: How do I make a user a student manager in a domain?
  - id: domains_users_manager_access_destroy
    intent: Revoke student manager access
    question: How do I take away a user's student manager access?
  phrasing_ops: 2
  slug: skilljar-domains-manager-access-api
- baseURL: https://api.skilljar.com/v1/
  baseurl_source: declared
  description: The Domains > Plans API from Skilljar — 2 operation(s) for domains > plans.
  name: Skilljar Domains > Plans API
  phrasing_intents:
  - id: domains_plan_list
    intent: List plans in a domain
    question: Which plans are available to learners in my Skilljar domain?
  - id: domains_plan_retrieve
    intent: Get a plan's details
    question: What title and registration URL does a specific plan have?
  phrasing_ops: 2
  slug: skilljar-domains-plans-api
- baseURL: https://api.skilljar.com/v1/
  baseurl_source: declared
  description: The Domains > Plans > Enrollments API from Skilljar — 2 operation(s) for domains > plans > enrollments.
  name: Skilljar Domains > Plans > Enrollments API
  phrasing_intents:
  - id: domains_plan_plan_enrollments_list
    intent: List enrollments in a plan
    question: Who is enrolled in a particular plan?
  - id: domains_plan_plan_enrollments_create
    intent: Enroll a user in a plan
    question: How do I give a user access to a plan?
  - id: domains_plan_plan_enrollments_retrieve
    intent: Get a plan enrollment
    question: What are the details of one user's plan enrollment?
  - id: domains_plan_plan_enrollments_update
    intent: Replace a plan enrollment
    question: How do I overwrite a plan enrollment record?
  - id: domains_plan_plan_enrollments_partial_update
    intent: Change a plan enrollment
    question: Can I deactivate a plan enrollment without replacing it?
  phrasing_ops: 5
  slug: skilljar-domains-plans-enrollments-api
- baseURL: https://api.skilljar.com/v1/
  baseurl_source: declared
  description: The Domains > Published Courses API from Skilljar — 2 operation(s) for domains > published courses.
  name: Skilljar Domains > Published Courses API
  phrasing_intents:
  - id: domains_published_courses_list
    intent: List courses published to a domain
    question: Which courses are published to my Skilljar domain?
  - id: domains_published_courses_create
    intent: Publish a course to a domain
    question: How do I make a course available to learners on my domain?
  - id: domains_published_courses_retrieve
    intent: Get a published course on a domain
    question: What settings are configured on a course published to my domain?
  - id: domains_published_courses_update
    intent: Replace a published course's settings
    question: How do I change the registration dates on a course already published to my domain?
  - id: domains_published_courses_partial_update
    intent: Update a published course
    question: Can I change a published course's visibility or registration settings?
  - id: domains_published_courses_destroy
    intent: Unpublish a course from a domain
    question: How do I remove a course from my domain so learners can no longer access it?
  phrasing_ops: 6
  slug: skilljar-domains-published-courses-api
- baseURL: https://api.skilljar.com/v1/
  baseurl_source: declared
  description: The Domains > Published Courses > Enrollments API from Skilljar — 2 operation(s) for domains > published courses > enrollments.
  name: Skilljar Domains > Published Courses > Enrollments API
  phrasing_intents:
  - id: domains_published_courses_enrollments_list
    intent: List enrollments in a published course
    question: Who is enrolled in a published course in my domain?
  - id: domains_published_courses_enrollments_create
    intent: Enroll a user in a published course
    question: How do I enroll a user in a published course?
  - id: domains_published_courses_enrollments_retrieve
    intent: Get one enrollment in a published course
    question: What purchase details are on a specific enrollment?
  - id: domains_published_courses_enrollments_update
    intent: Replace a course enrollment
    question: Can I overwrite all enrollment details for a course?
  - id: domains_published_courses_enrollments_partial_update
    intent: Extend or pause a course enrollment
    question: Can I pause a user's course enrollment without replacing it?
  phrasing_ops: 5
  slug: skilljar-domains-published-courses-enrollments-api
- baseURL: https://api.skilljar.com/v1/
  baseurl_source: declared
  description: The Domains > Published Courses > Prerequisites API from Skilljar — 2 operation(s) for domains > published courses > prerequisites.
  name: Skilljar Domains > Published Courses > Prerequisites API
  phrasing_intents:
  - id: domains_published_courses_published_course_prerequisites_list
    intent: List prerequisites of a published course
    question: What prerequisite courses does a published course require?
  - id: domains_published_courses_published_course_prerequisites_create
    intent: Add a prerequisite to a published course
    question: How do I require another course as a prerequisite for a published course?
  - id: domains_published_courses_published_course_prerequisites_destroy
    intent: Remove a prerequisite from a published course
    question: How do I stop a published course from requiring another course?
  phrasing_ops: 3
  slug: skilljar-domains-published-courses-prerequisites-api
- baseURL: https://api.skilljar.com/v1/
  baseurl_source: declared
  description: The Domains > Published Courses > Reenrollment Rule API from Skilljar — 1 operation(s) for domains > published courses > reenrollment rule.
  name: Skilljar Domains > Published Courses > Reenrollment Rule API
  phrasing_intents:
  - id: domains_published_courses_reenrollment_rule_retrieve
    intent: Get a published course's reenrollment rule
    question: How often can a learner reenroll in my published course?
  - id: domains_published_courses_reenrollment_rule_create
    intent: Set a published course's reenrollment rule
    question: How do I let learners reenroll in a course every few months?
  - id: domains_published_courses_reenrollment_rule_update
    intent: Replace a published course's reenrollment rule
    question: Can I overwrite the whole reenrollment rule for a course?
  - id: domains_published_courses_reenrollment_rule_partial_update
    intent: Change part of a published course's reenrollment rule
    question: Can I change just the cycle length of a course's reenrollment rule?
  - id: domains_published_courses_reenrollment_rule_destroy
    intent: Remove a published course's reenrollment rule
    question: Can I stop reenrolling learners in a course?
  phrasing_ops: 5
  slug: skilljar-domains-published-courses-reenrollment-rule-api
- baseURL: https://api.skilljar.com/v1/
  baseurl_source: declared
  description: The Domains > Published Courses > Student Group Prerequisites API from Skilljar — 2 operation(s) for domains > published courses > student group prerequisites.
  name: Skilljar Domains > Published Courses > Student Group Prerequisites API
  phrasing_intents:
  - id: domains_published_courses_student_group_prerequisites_list
    intent: List student groups that are prerequisites for a course
    question: Which student groups must a learner belong to before enrolling in a published course?
  - id: domains_published_courses_student_group_prerequisites_create
    intent: Add a student group as a prerequisite for a course
    question: How do I require a specific student group to enroll in a course?
  - id: domains_published_courses_student_group_prerequisites_retrieve
    intent: Get one student group prerequisite for a course
    question: What student group prerequisite is set on a published course?
  - id: domains_published_courses_student_group_prerequisites_destroy
    intent: Remove a student group prerequisite from a course
    question: How do I stop a student group from being a prerequisite for a course?
  phrasing_ops: 4
  slug: skilljar-domains-published-courses-student-group-prerequisites-api
- baseURL: https://api.skilljar.com/v1/
  baseurl_source: declared
  description: The Domains > Published Courses > Tags API from Skilljar — 2 operation(s) for domains > published courses > tags.
  name: Skilljar Domains > Published Courses > Tags API
  phrasing_intents:
  - id: domains_published_courses_tags_list
    intent: List tags on a published course
    question: Which tags are attached to a published course?
  - id: domains_published_courses_tags_create
    intent: Add a tag to a published course
    question: How do I tag a published course?
  - id: domains_published_courses_tags_retrieve
    intent: Get a tag on a published course
    question: What does a particular tag on a published course contain?
  - id: domains_published_courses_tags_destroy
    intent: Remove a tag from a published course
    question: How do I remove a tag from a published course?
  phrasing_ops: 4
  slug: skilljar-domains-published-courses-tags-api
- baseURL: https://api.skilljar.com/v1/
  baseurl_source: declared
  description: The Domains > Published Courses > Visibility Overrides API from Skilljar — 2 operation(s) for domains > published courses > visibility overrides.
  name: Skilljar Domains > Published Courses > Visibility Overrides API
  phrasing_intents:
  - id: domains_published_courses_visibility_overrides_list
    intent: List who can see a published course
    question: Which student groups have special visibility set on a published course?
  - id: domains_published_courses_visibility_overrides_create
    intent: Make a group see a published course
    question: How do I let a student group see a published course?
  - id: domains_published_courses_visibility_overrides_retrieve
    intent: Get one group's course visibility override
    question: What visibility override exists for a single group on a course?
  - id: domains_published_courses_visibility_overrides_destroy
    intent: Remove a group's course visibility override
    question: How do I stop a group from seeing a published course?
  phrasing_ops: 4
  slug: skilljar-domains-published-courses-visibility-overrides-api
- baseURL: https://api.skilljar.com/v1/
  baseurl_source: declared
  description: The Domains > Published Paths API from Skilljar — 2 operation(s) for domains > published paths.
  name: Skilljar Domains > Published Paths API
  phrasing_intents:
  - id: domains_published_paths_list
    intent: List published learning paths on a domain
    question: Which learning paths are published on my Skilljar domain?
  - id: domains_published_paths_create
    intent: Publish a new learning path
    question: How do I publish a new learning path to a domain?
  - id: domains_published_paths_retrieve
    intent: Get a published learning path
    question: What are the details of one published learning path?
  - id: domains_published_paths_update
    intent: Update a published Learning Path
    question: How do I change the slug of a Learning Path that has already been published?
  - id: domains_published_paths_partial_update
    intent: Partially update a published learning path
    question: Can I change just the slug of a published learning path?
  - id: domains_published_paths_destroy
    intent: Delete a published learning path
    question: How do I remove a published learning path from a domain?
  phrasing_ops: 6
  slug: skilljar-domains-published-paths-api
- baseURL: https://api.skilljar.com/v1/
  baseurl_source: declared
  description: The Domains > Published Paths > Enrollments API from Skilljar — 2 operation(s) for domains > published paths > enrollments.
  name: Skilljar Domains > Published Paths > Enrollments API
  phrasing_intents:
  - id: domains_published_paths_published_path_enrollments_list
    intent: List enrollments in a published path
    question: Who is enrolled in one of my published paths?
  - id: domains_published_paths_published_path_enrollments_create
    intent: Enroll a user in a published path
    question: How do I enroll a user in a published path?
  - id: domains_published_paths_published_path_enrollments_retrieve
    intent: Get one published path enrollment
    question: What are the details of a specific path enrollment?
  - id: domains_published_paths_published_path_enrollments_update
    intent: Set a published path enrollment's expiry or active state
    question: How do I extend or expire a user's access to a path?
  - id: domains_published_paths_published_path_enrollments_partial_update
    intent: Change one field of a published path enrollment
    question: Can I change just the expiry date of a path enrollment?
  phrasing_ops: 5
  slug: skilljar-domains-published-paths-enrollments-api
- baseURL: https://api.skilljar.com/v1/
  baseurl_source: declared
  description: The Domains > Published Paths > Labels API from Skilljar — 2 operation(s) for domains > published paths > labels.
  name: Skilljar Domains > Published Paths > Labels API
  phrasing_intents:
  - id: domains_published_paths_labels_list
    intent: List labels on a published path
    question: What labels are attached to a published path?
  - id: domains_published_paths_labels_create
    intent: Label a published path
    question: How do I tag a published path with a label?
  - id: domains_published_paths_labels_retrieve
    intent: Get a label on a published path
    question: What details does a label on a published path have?
  - id: domains_published_paths_labels_destroy
    intent: Remove a label from a published path
    question: How do I remove a label from a published path?
  phrasing_ops: 4
  slug: skilljar-domains-published-paths-labels-api
- baseURL: https://api.skilljar.com/v1/
  baseurl_source: declared
  description: The Domains > Published Paths > Path Items API from Skilljar — 2 operation(s) for domains > published paths > path items.
  name: Skilljar Domains > Published Paths > Path Items API
  phrasing_intents:
  - id: domains_published_paths_path_items_list
    intent: List items in a published learning path
    question: What courses are in a published path, in the order they appear?
  - id: domains_published_paths_path_items_create
    intent: Add a course to a published path
    question: How do I add a course to the sequence of a published learning path?
  - id: domains_published_paths_path_items_retrieve
    intent: Get one item in a published path
    question: Which course is at a particular position in a published path?
  - id: domains_published_paths_path_items_update
    intent: Replace a published path item
    question: How do I change the course or order of a path item in a published path?
  - id: domains_published_paths_path_items_partial_update
    intent: Reorder a published path item
    question: Can I move a course to a different position in a published path without replacing it?
  - id: domains_published_paths_path_items_destroy
    intent: Remove a course from a published path
    question: How do I take a course out of a published learning path?
  phrasing_ops: 6
  slug: skilljar-domains-published-paths-path-items-api
- baseURL: https://api.skilljar.com/v1/
  baseurl_source: declared
  description: The Domains > Published Paths > Tags API from Skilljar — 2 operation(s) for domains > published paths > tags.
  name: Skilljar Domains > Published Paths > Tags API
  phrasing_intents:
  - id: domains_published_paths_tags_list
    intent: List tags on a published path
    question: Which tags are attached to a published path?
  - id: domains_published_paths_tags_create
    intent: Add a tag to a published path
    question: How do I tag a published path for filtering?
  - id: domains_published_paths_tags_retrieve
    intent: Get a tag on a published path
    question: What does a specific tag on a published path say?
  - id: domains_published_paths_tags_destroy
    intent: Remove a tag from a published path
    question: How do I untag a published path?
  phrasing_ops: 4
  slug: skilljar-domains-published-paths-tags-api
- baseURL: https://api.skilljar.com/v1/
  baseurl_source: declared
  description: The Domains > Published Paths > Visibility Overrides API from Skilljar — 2 operation(s) for domains > published paths > visibility overrides.
  name: Skilljar Domains > Published Paths > Visibility Overrides API
  phrasing_intents:
  - id: domains_published_paths_visibility_overrides_list
    intent: List visibility overrides for a published path
    question: Which student groups can see a published path?
  - id: domains_published_paths_visibility_overrides_create
    intent: Make a published path visible to a student group
    question: How do I let a student group see a published path?
  - id: domains_published_paths_visibility_overrides_retrieve
    intent: Get one student group's visibility override
    question: Is a particular student group allowed to see a published path?
  - id: domains_published_paths_visibility_overrides_destroy
    intent: Remove a student group's visibility override
    question: How do I stop a student group from seeing a published path?
  phrasing_ops: 4
  slug: skilljar-domains-published-paths-visibility-overrides-api
- baseURL: https://api.skilljar.com/v1/
  baseurl_source: declared
  description: The Domains > Signup Fields API from Skilljar — 1 operation(s) for domains > signup fields.
  name: Skilljar Domains > Signup Fields API
  phrasing_intents:
  - id: domains_signup_fields_list
    intent: List signup fields for a domain
    question: What fields does a domain collect from users signing up?
  phrasing_ops: 1
  slug: skilljar-domains-signup-fields-api
- baseURL: https://api.skilljar.com/v1/
  baseurl_source: declared
  description: The Domains > Users API from Skilljar — 3 operation(s) for domains > users.
  name: Skilljar Domains > Users API
  phrasing_intents:
  - id: domains_users_list
    intent: List users in a domain
    question: Who are the users enrolled in my private domain?
  - id: domains_users_create
    intent: Add a user to a domain
    question: How do I add a new learner to a private Skilljar domain?
  - id: domains_users_retrieve
    intent: Get a user's domain details
    question: What details are stored for one learner in my domain?
  - id: domains_users_update
    intent: Replace a user's domain membership
    question: Can I deactivate a learner's access to my private domain?
  - id: domains_users_partial_update
    intent: Change a user's domain membership
    question: Can I deactivate a learner without replacing their whole record?
  - id: bulk_create_domain_users
    intent: Add many users to a domain at once
    question: Can I import a batch of learners into my domain in one request?
  phrasing_ops: 6
  slug: skilljar-domains-users-api
- baseURL: https://api.skilljar.com/v1/
  baseurl_source: declared
  description: The Domains > Users > Invites API from Skilljar — 2 operation(s) for domains > users > invites.
  name: Skilljar Domains > Users > Invites API
  phrasing_intents:
  - id: domains_users_invites_list
    intent: List a user's invitations to a domain
    question: Which invitations have been sent to a user in a domain?
  - id: domains_users_invites_create
    intent: Invite a user to a domain
    question: How do I invite a user to join a domain?
  - id: domains_users_invites_retrieve
    intent: Get a user's invitation to a domain
    question: What are the details of one invitation sent to a user?
  phrasing_ops: 3
  slug: skilljar-domains-users-invites-api
- baseURL: https://api.skilljar.com/v1/
  baseurl_source: declared
  description: The Domains > Users > Signup Fields API from Skilljar — 3 operation(s) for domains > users > signup fields.
  name: Skilljar Domains > Users > Signup Fields API
  phrasing_intents:
  - id: domains_users_signup_fields_list
    intent: List a user's signup field values
    question: What values have been filled in on a user's signup form?
  - id: domains_users_signup_fields_create
    intent: Set one signup field value for a user
    question: How do I set a single custom field value on a user's profile?
  - id: domains_users_signup_fields_bulk_create
    intent: Set many signup field values at once
    question: Can I update several signup fields for a user in one request?
  - id: domains_users_signup_fields_retrieve
    intent: Get one signup field value
    question: What value is stored in a specific signup field for a user?
  phrasing_ops: 4
  slug: skilljar-domains-users-signup-fields-api
- baseURL: https://api.skilljar.com/v1/
  baseurl_source: declared
  description: The Group Categories API from Skilljar — 2 operation(s) for group categories.
  name: Skilljar Group Categories API
  phrasing_intents:
  - id: group_categories_list
    intent: List student group categories
    question: What group categories exist to organize student groups?
  - id: group_categories_retrieve
    intent: Get a student group category
    question: What are the details of one student group category?
  phrasing_ops: 2
  slug: skilljar-group-categories-api
- baseURL: https://api.skilljar.com/v1/
  baseurl_source: declared
  description: The Groups > Access Code Pools API from Skilljar — 2 operation(s) for groups > access code pools.
  name: Skilljar Groups > Access Code Pools API
  phrasing_intents:
  - id: groups_access_code_pools_list
    intent: List access code pools assigned to a group
    question: Which access code pools are assigned to a group?
  - id: groups_access_code_pools_create
    intent: Assign an access code pool to a group
    question: How do I give a group access to an access code pool?
  - id: groups_access_code_pools_retrieve
    intent: Get an access code pool assigned to a group
    question: What are the details of an access code pool on a group?
  - id: groups_access_code_pools_destroy
    intent: Remove an access code pool from a group
    question: How do I take an access code pool away from a group?
  phrasing_ops: 4
  slug: skilljar-groups-access-code-pools-api
- baseURL: https://api.skilljar.com/v1/
  baseurl_source: declared
  description: The Groups API from Skilljar — 2 operation(s) for groups.
  name: Skilljar Groups API
  phrasing_intents:
  - id: groups_list
    intent: List groups
    question: Which groups exist in my organization?
  - id: groups_create
    intent: Create a group
    question: How do I create a new group for my learners?
  - id: groups_retrieve
    intent: Get a group's details
    question: What discount and user count does a group have?
  - id: groups_update
    intent: Replace a group's details
    question: How do I overwrite a group's name and discount in one request?
  - id: groups_partial_update
    intent: Change a group's details
    question: Can I change just a group's discount without touching its name?
  - id: groups_destroy
    intent: Delete a group
    question: How do I permanently remove a group and its user associations?
  phrasing_ops: 6
  slug: skilljar-groups-api
- baseURL: https://api.skilljar.com/v1/
  baseurl_source: declared
  description: The Groups > Email Domain Rules API from Skilljar — 1 operation(s) for groups > email domain rules.
  name: Skilljar Groups > Email Domain Rules API
  phrasing_intents:
  - id: groups_email_domain_rules_list
    intent: List email domains auto-enrolled in a group
    question: Which email domains automatically enroll users into a group?
  - id: groups_email_domain_rules_partial_update
    intent: Add or remove email domains from group auto-enrollment
    question: How do I auto-enroll everyone at a company email domain into a group?
  phrasing_ops: 2
  slug: skilljar-groups-email-domain-rules-api
- baseURL: https://api.skilljar.com/v1/
  baseurl_source: declared
  description: The Groups > Users API from Skilljar — 2 operation(s) for groups > users.
  name: Skilljar Groups > Users API
  phrasing_intents:
  - id: groups_users_list
    intent: List users in a group
    question: Who are the members of a particular group?
  - id: groups_users_create
    intent: Add a user to a group
    question: How do I add a user to a group?
  - id: groups_users_retrieve
    intent: Get a user's group membership
    question: What are the details of a user's membership in a group?
  - id: groups_users_destroy
    intent: Remove a user from a group
    question: How do I take a user out of a group?
  phrasing_ops: 4
  slug: skilljar-groups-users-api
- baseURL: https://api.skilljar.com/v1/
  baseurl_source: declared
  description: The Instructor Led Events > Sessions API from Skilljar — 2 operation(s) for instructor led events > sessions.
  name: Skilljar Instructor Led Events > Sessions API
  phrasing_intents:
  - id: ilt_sessions_list
    intent: List instructor-led training sessions
    question: What instructor-led training sessions have been scheduled?
  - id: ilt_sessions_create
    intent: Create an instructor-led training session
    question: How do I schedule a live training session with an instructor?
  - id: ilt_sessions_retrieve
    intent: Get an instructor-led training session
    question: What are the details of one scheduled training session?
  - id: ilt_sessions_update
    intent: Update an instructor-led training session
    question: Can I reschedule an existing training session?
  phrasing_ops: 4
  slug: skilljar-instructor-led-events-sessions-api
- baseURL: https://api.skilljar.com/v1/
  baseurl_source: declared
  description: The Instructor Led Training > Instructors API from Skilljar — 2 operation(s) for instructor led training > instructors.
  name: Skilljar Instructor Led Training > Instructors API
  phrasing_intents:
  - id: ilt_instructors_list
    intent: List instructor-led training instructors
    question: Which instructors are set up for my instructor-led training?
  - id: ilt_instructors_create
    intent: Add an instructor-led training instructor
    question: How do I add a new instructor to my instructor-led training?
  - id: ilt_instructors_retrieve
    intent: Get an instructor-led training instructor
    question: What are the details of one ILT instructor?
  - id: ilt_instructors_update
    intent: Replace an instructor-led training instructor
    question: How do I replace an ILT instructor's email address?
  - id: ilt_instructors_partial_update
    intent: Change an instructor-led training instructor
    question: Can I change just an ILT instructor's email?
  - id: ilt_instructors_destroy
    intent: Delete an instructor-led training instructor
    question: How do I remove an instructor from instructor-led training?
  phrasing_ops: 6
  slug: skilljar-instructor-led-training-instructors-api
- baseURL: https://api.skilljar.com/v1/
  baseurl_source: declared
  description: The Instructor Led Training > Multi-Session Events API from Skilljar — 2 operation(s) for instructor led training > multi-session events.
  name: Skilljar Instructor Led Training > Multi-Session Events API
  phrasing_intents:
  - id: ilt_multi_session_events_list
    intent: List instructor-led training multi-session events
    question: Which multi-session instructor-led training events are scheduled in my organization?
  - id: ilt_multi_session_events_create
    intent: Create an instructor-led training multi-session event
    question: How do I schedule a multi-session live training event for a lesson?
  - id: ilt_multi_session_events_retrieve
    intent: Get an instructor-led training multi-session event
    question: What lesson and seat count does a specific ILT multi-session event have?
  - id: ilt_multi_session_events_update
    intent: Replace an instructor-led training multi-session event
    question: How do I fully replace a multi-session training event's lesson and name?
  - id: ilt_multi_session_events_partial_update
    intent: Update an ILT multi-session event
    question: Can I change the name or total seats of an instructor-led multi-session event?
  phrasing_ops: 5
  slug: skilljar-instructor-led-training-multi-session-events-api
- baseURL: https://api.skilljar.com/v1/
  baseurl_source: declared
  description: The Labels API from Skilljar — 2 operation(s) for labels.
  name: Skilljar Labels API
  phrasing_intents:
  - id: labels_list
    intent: List labels
    question: What labels exist in my organization?
  - id: labels_create
    intent: Create a label
    question: How do I add a new label to organize resources?
  - id: labels_retrieve
    intent: Get a label
    question: What name does a particular label have?
  - id: labels_update
    intent: Replace a label's name
    question: Can I overwrite a label's name with a PUT request?
  - id: labels_partial_update
    intent: Rename a label with PATCH
    question: Can I change just a label's name using a PATCH request?
  - id: labels_destroy
    intent: Delete a label
    question: How do I permanently remove a label?
  phrasing_ops: 6
  slug: skilljar-labels-api
- baseURL: https://api.skilljar.com/v1/
  baseurl_source: declared
  description: The Lesson Progress API from Skilljar — 1 operation(s) for lesson progress.
  name: Skilljar Lesson Progress API
  phrasing_intents:
  - id: lesson_progress_retrieve
    intent: Get a student's lesson progress
    question: Has a student finished a particular lesson yet?
  - id: lesson_progress_update
    intent: Mark a lesson complete or set a score
    question: How do I mark a student as finished a lesson?
  - id: lesson_progress_partial_update
    intent: Record progress on one lesson
    question: Can I record that a student watched a lesson without setting a score?
  phrasing_ops: 3
  slug: skilljar-lesson-progress-api
- baseURL: https://api.skilljar.com/v1/
  baseurl_source: declared
  description: The Lessons > Lesson Content Items API from Skilljar — 2 operation(s) for lessons > lesson content items.
  name: Skilljar Lessons > Lesson Content Items API
  phrasing_intents:
  - id: lessons_content_items_list
    intent: List the content items in a lesson
    question: What videos, documents and quizzes make up a lesson?
  - id: lessons_content_items_create
    intent: Add a content item to a lesson
    question: How do I add a video or quiz to a lesson?
  - id: lessons_content_items_retrieve
    intent: Get one lesson content item
    question: How do I fetch a single video or quiz inside a lesson?
  - id: lessons_content_items_update
    intent: Replace a lesson content item
    question: How do I overwrite a lesson content item's title and order?
  - id: lessons_content_items_partial_update
    intent: Change one field of a lesson content item
    question: Can I move a lesson content item to a different order without resending the rest?
  phrasing_ops: 5
  slug: skilljar-lessons-lesson-content-items-api
- baseURL: https://api.skilljar.com/v1/
  baseurl_source: declared
  description: The Lessons > Rating Content Blocks API from Skilljar — 2 operation(s) for lessons > rating content blocks.
  name: Skilljar Lessons > Rating Content Blocks API
  phrasing_intents:
  - id: lessons_rating_content_blocks_create
    intent: Add a rating block to a lesson
    question: How do I ask learners to rate a lesson?
  - id: lessons_rating_content_blocks_retrieve
    intent: Get a lesson rating block
    question: What rating question is on a lesson's rating block?
  - id: lessons_rating_content_blocks_update
    intent: Replace a lesson rating block
    question: How do I overwrite a lesson's rating block?
  - id: lessons_rating_content_blocks_partial_update
    intent: Edit a lesson rating block
    question: Can I change just the follow-up question on a lesson rating block?
  - id: lessons_rating_content_blocks_destroy
    intent: Delete a lesson rating block
    question: How do I remove a rating block from a lesson?
  phrasing_ops: 5
  slug: skilljar-lessons-rating-content-blocks-api
- baseURL: https://api.skilljar.com/v1/
  baseurl_source: declared
  description: The License Package Seats API from Skilljar — 2 operation(s) for license package seats.
  name: Skilljar License Package Seats API
  phrasing_intents:
  - id: license_packages_students_list
    intent: List students in a license package
    question: Who is enrolled in a license package?
  - id: license_packages_students_create
    intent: Enroll a student in a license package
    question: How do I give someone a seat in a license package?
  - id: license_packages_students_update
    intent: Activate or deactivate a license seat
    question: How do I reactivate a student's seat in a license package?
  - id: license_packages_students_partial_update
    intent: Toggle a license seat's active status
    question: Can I mark a student's seat as active without a full update?
  phrasing_ops: 4
  slug: skilljar-license-package-seats-api
- baseURL: https://api.skilljar.com/v1/
  baseurl_source: declared
  description: The License Packages API from Skilljar — 2 operation(s) for license packages.
  name: Skilljar License Packages API
  phrasing_intents:
  - id: license_packages_list
    intent: List license packages
    question: Which license packages have been issued to my customers?
  - id: license_packages_create
    intent: Create a license package
    question: How do I issue a batch of licenses to a customer?
  - id: license_packages_retrieve
    intent: Get a license package
    question: What offers and seat limits does a license package include?
  - id: license_packages_partial_update
    intent: Update a license package
    question: Can I change the number of licenses in an existing package?
  - id: license_packages_destroy
    intent: Delete a license package
    question: How do I revoke a license package I issued by mistake?
  phrasing_ops: 5
  slug: skilljar-license-packages-api
- baseURL: https://api.skilljar.com/v1/
  baseurl_source: declared
  description: The Offers API from Skilljar — 2 operation(s) for offers.
  name: Skilljar Offers API
  phrasing_intents:
  - id: offers_list
    intent: List offers available to my organization
    question: Which offers are available to my organization?
  - id: offers_retrieve
    intent: Get an offer
    question: What are the details of a specific offer?
  - id: offers_update
    intent: Update an à la carte offer
    question: How do I change the price of an à la carte offer?
  - id: offers_partial_update
    intent: Change an à la carte offer's price
    question: Can I change just the price of an à la carte offer?
  phrasing_ops: 4
  slug: skilljar-offers-api
- baseURL: https://api.skilljar.com/v1/
  baseurl_source: declared
  description: The Paths API from Skilljar — 2 operation(s) for paths.
  name: Skilljar Paths API
  phrasing_intents:
  - id: paths_list
    intent: List learning paths
    question: What learning paths are available to my organization?
  - id: paths_retrieve
    intent: Get a learning path
    question: What items and structure does a learning path contain?
  - id: paths_update
    intent: Replace a learning path
    question: How do I rename a learning path or change its description?
  - id: paths_partial_update
    intent: Rename or edit a learning path
    question: Can I change just the title of a learning path without resending the rest?
  - id: paths_destroy
    intent: Delete a learning path
    question: How do I permanently remove a learning path?
  phrasing_ops: 5
  slug: skilljar-paths-api
- baseURL: https://api.skilljar.com/v1/
  baseurl_source: declared
  description: The Paths > Path Items API from Skilljar — 2 operation(s) for paths > path items.
  name: Skilljar Paths > Path Items API
  phrasing_intents:
  - id: paths_path_items_list
    intent: List the items of a learning path
    question: What courses and resources are in a learning path?
  - id: paths_path_items_retrieve
    intent: Get one item of a learning path
    question: How do I see the details of one item in a learning path?
  phrasing_ops: 2
  slug: skilljar-paths-path-items-api
- baseURL: https://api.skilljar.com/v1/
  baseurl_source: declared
  description: The Ping API from Skilljar — 1 operation(s) for ping.
  name: Skilljar Ping API
  phrasing_intents:
  - id: ping_retrieve
    intent: Ping the Skilljar API
    question: Is the Skilljar API up and reachable?
  phrasing_ops: 1
  slug: skilljar-ping-api
- baseURL: https://api.skilljar.com/v1/
  baseurl_source: declared
  description: The Progress Tokens API from Skilljar — 2 operation(s) for progress tokens.
  name: Skilljar Progress Tokens API
  phrasing_intents:
  - id: progresstokens_list
    intent: List progress tokens
    question: Which progress tokens are set up for my learners?
  - id: progresstokens_retrieve
    intent: Get a progress token
    question: What is the status of a specific progress token?
  - id: progresstokens_update
    intent: Mark a progress token complete
    question: How do I record that a learner finished a task with a progress token?
  - id: progresstokens_partial_update
    intent: Partially update a progress token
    question: Can I change just the score on a progress token without resending everything?
  phrasing_ops: 4
  slug: skilljar-progress-tokens-api
- baseURL: https://api.skilljar.com/v1/
  baseurl_source: declared
  description: The Promo Codes > Codes API from Skilljar — 2 operation(s) for promo codes > codes.
  name: Skilljar Promo Codes > Codes API
  phrasing_intents:
  - id: promo_codes_list
    intent: List promo codes
    question: Which promo codes are still active in my organization?
  - id: promo_codes_create
    intent: Create a promo code
    question: How do I create a promo code for a course offer?
  - id: promo_codes_retrieve
    intent: Get a promo code
    question: What are the details and status of one promo code?
  - id: promo_codes_update
    intent: Activate or set a promo code's uses
    question: How do I make a promo code active and cap how many times it can be used?
  - id: promo_codes_partial_update
    intent: Partial update of a promo code
    question: Can I change only a promo code's maximum uses without sending the code?
  - id: promo_codes_destroy
    intent: Delete a promo code
    question: How do I delete a promo code I no longer offer?
  phrasing_ops: 6
  slug: skilljar-promo-codes-codes-api
- baseURL: https://api.skilljar.com/v1/
  baseurl_source: declared
  description: The Promo Codes > Pools API from Skilljar — 2 operation(s) for promo codes > pools.
  name: Skilljar Promo Codes > Pools API
  phrasing_intents:
  - id: promo_code_pools_list
    intent: List promo code pools
    question: Which promo code pools exist in my organization?
  - id: promo_code_pools_create
    intent: Create a promo code pool
    question: How do I create a pool of promo codes for an offer?
  - id: promo_code_pools_retrieve
    intent: Get a promo code pool
    question: What discount type and usage limits does a promo code pool have?
  - id: promo_code_pools_update
    intent: Replace a promo code pool's start date
    question: How do I change when a promo code pool starts?
  - id: promo_code_pools_partial_update
    intent: Pause or rename a promo code pool
    question: Can I pause a promo code pool without deleting it?
  - id: promo_code_pools_destroy
    intent: Delete a promo code pool
    question: What happens to promo codes when I delete their pool?
  phrasing_ops: 6
  slug: skilljar-promo-codes-pools-api
- baseURL: https://api.skilljar.com/v1/
  baseurl_source: declared
  description: The Promo Codes > Promo Code Pools > Offers API from Skilljar — 2 operation(s) for promo codes > promo code pools > offers.
  name: Skilljar Promo Codes > Promo Code Pools > Offers API
  phrasing_intents:
  - id: promo_code_pools_offers_list
    intent: List offers attached to a promo code pool
    question: Which offers are attached to a promo code pool?
  - id: promo_code_pools_offers_create
    intent: Attach offers to a promo code pool
    question: How do I add offers to a promo code pool?
  - id: promo_code_pools_offers_destroy
    intent: Remove an offer from a promo code pool
    question: How do I detach an offer from a promo code pool?
  phrasing_ops: 3
  slug: skilljar-promo-codes-promo-code-pools-offers-api
- baseURL: https://api.skilljar.com/v1/
  baseurl_source: declared
  description: The Purchases API from Skilljar — 2 operation(s) for purchases.
  name: Skilljar Purchases API
  phrasing_intents:
  - id: purchases_retrieve
    intent: Get a purchase's status and items
    question: Has a customer's purchase been paid and refunded?
  - id: purchases_update
    intent: Set a purchase's state
    question: Can I change a purchase's state to refunded?
  - id: purchases_partial_update
    intent: Partially update a purchase
    question: Can I change just the price of a purchase without a full PUT?
  - id: purchases_fulfill_create
    intent: Mark a purchase fulfilled
    question: How do I enroll a customer in courses after payment?
  phrasing_ops: 4
  slug: skilljar-purchases-api
- baseURL: https://api.skilljar.com/v1/
  baseurl_source: declared
  description: The Question Banks API from Skilljar — 2 operation(s) for question banks.
  name: Skilljar Question Banks API
  phrasing_intents:
  - id: question_banks_list
    intent: List question banks
    question: Which question banks exist in my organization?
  - id: question_banks_create
    intent: Create a question bank
    question: How do I create a bank of reusable quiz questions?
  - id: question_banks_retrieve
    intent: Get a question bank
    question: What questions are in a particular question bank?
  - id: question_banks_update
    intent: Replace a question bank
    question: Can I overwrite a question bank's name and questions?
  - id: question_banks_partial_update
    intent: Rename a question bank
    question: Can I rename a question bank without resending its questions?
  - id: question_banks_destroy
    intent: Delete a question bank
    question: Can I permanently remove a question bank?
  phrasing_ops: 6
  slug: skilljar-question-banks-api
- baseURL: https://api.skilljar.com/v1/
  baseurl_source: declared
  description: The Question Banks > Questions API from Skilljar — 2 operation(s) for question banks > questions.
  name: Skilljar Question Banks > Questions API
  phrasing_intents:
  - id: question_banks_questions_list
    intent: List questions in a question bank
    question: What questions are in a particular question bank?
  - id: question_banks_questions_retrieve
    intent: Get a question and its answers
    question: Can I see the answers attached to a question?
  - id: question_banks_questions_destroy
    intent: Delete a question from a question bank
    question: How do I remove a question from a question bank?
  phrasing_ops: 3
  slug: skilljar-question-banks-questions-api
- baseURL: https://api.skilljar.com/v1/
  baseurl_source: declared
  description: The Quiz Questions API from Skilljar — 2 operation(s) for quiz questions.
  name: Skilljar Quiz Questions API
  slug: skilljar-quiz-questions-api
- baseURL: https://api.skilljar.com/v1/
  baseurl_source: declared
  description: The Quizzes API from Skilljar — 2 operation(s) for quizzes.
  name: Skilljar Quizzes API
  phrasing_intents:
  - id: quizzes_list
    intent: List quizzes
    question: Which quizzes exist in my organization?
  - id: quizzes_create
    intent: Create a quiz
    question: How do I create a quiz with a passing percentage and time limit?
  - id: quizzes_retrieve
    intent: Get a quiz
    question: What settings does a particular quiz have?
  - id: quizzes_update
    intent: Replace a quiz's settings
    question: How do I overwrite every setting of an existing quiz?
  - id: quizzes_partial_update
    intent: Change some quiz settings
    question: Can I change just the passing percentage of a quiz?
  - id: quizzes_destroy
    intent: Delete a quiz
    question: How do I permanently delete a quiz?
  phrasing_ops: 6
  slug: skilljar-quizzes-api
- baseURL: https://api.skilljar.com/v1/
  baseurl_source: declared
  description: The Quizzes > Question Banks API from Skilljar — 2 operation(s) for quizzes > question banks.
  name: Skilljar Quizzes > Question Banks API
  phrasing_intents:
  - id: quizzes_question_banks_list
    intent: List question banks on a quiz
    question: Which question banks are assigned to a quiz?
  - id: quizzes_question_banks_retrieve
    intent: Get a question bank on a quiz
    question: How many questions and quiz associations does a question bank have?
  phrasing_ops: 2
  slug: skilljar-quizzes-question-banks-api
- baseURL: https://api.skilljar.com/v1/
  baseurl_source: declared
  description: The Quizzes > Questions API from Skilljar — 2 operation(s) for quizzes > questions.
  name: Skilljar Quizzes > Questions API
  phrasing_intents:
  - id: quizzes_questions_list
    intent: List questions in a quiz
    question: What questions are in a particular quiz?
  - id: quizzes_questions_retrieve
    intent: Get one question in a quiz
    question: How do I see the answers attached to a quiz question?
  - id: quizzes_questions_destroy
    intent: Delete a question from a quiz
    question: Can I remove a question from a quiz?
  phrasing_ops: 3
  slug: skilljar-quizzes-questions-api
- baseURL: https://api.skilljar.com/v1/
  baseurl_source: declared
  description: The tags API from Skilljar — 2 operation(s) for tags.
  name: Skilljar Tags API
  phrasing_intents:
  - id: tags_list
    intent: List tags
    question: What tags are defined in my Skilljar organization?
  - id: tags_create
    intent: Create a tag
    question: How do I create a new tag for my courses?
  - id: tags_retrieve
    intent: Get a tag
    question: What is the name of a specific tag?
  - id: tags_update
    intent: Replace a tag's name
    question: How do I change a tag's name with a PUT request?
  - id: tags_partial_update
    intent: Rename a tag with a PATCH
    question: Can I change just a tag's name using a PATCH?
  - id: tags_destroy
    intent: Delete a tag
    question: How do I delete a tag I no longer use?
  phrasing_ops: 6
  slug: skilljar-tags-api
- baseURL: https://api.skilljar.com/v1/
  baseurl_source: declared
  description: The Training Credit Codes API from Skilljar — 2 operation(s) for training credit codes.
  name: Skilljar Training Credit Codes API
  phrasing_intents:
  - id: training_credit_codes_list
    intent: List training credit codes
    question: Which training credit codes have we issued?
  - id: training_credit_codes_create
    intent: Create a training credit code
    question: How do I issue a new training credit code?
  - id: training_credit_codes_retrieve
    intent: Get a training credit code
    question: What are the details of one training credit code?
  - id: training_credit_codes_partial_update
    intent: Update a training credit code
    question: Can I change the expiration date of a credit code?
  phrasing_ops: 4
  slug: skilljar-training-credit-codes-api
- baseURL: https://api.skilljar.com/v1/
  baseurl_source: declared
  description: The Users API from Skilljar — 3 operation(s) for users.
  name: Skilljar Users API
  phrasing_intents:
  - id: users_list
    intent: List users across domains
    question: Which users have registered on any domain in my organization?
  - id: users_retrieve
    intent: Get a user's profile and course overview
    question: What has a specific user registered for and completed?
  - id: users_update
    intent: Replace a user's details
    question: How do I change a user's email address?
  - id: users_partial_update
    intent: Change a user's name or email
    question: Can I change just a user's first name?
  - id: users_anonymize_create
    intent: Permanently anonymize a user
    question: How do I permanently remove a user's personal data?
  phrasing_ops: 5
  slug: skilljar-users-api
- baseURL: https://api.skilljar.com/v1/
  baseurl_source: declared
  description: The Users > Groups API from Skilljar — 1 operation(s) for users > groups.
  name: Skilljar Users > Groups API
  phrasing_intents:
  - id: users_groups_list
    intent: List the groups a user belongs to
    question: Which groups is a particular user a member of?
  phrasing_ops: 1
  slug: skilljar-users-groups-api
- baseURL: https://api.skilljar.com/v1/
  baseurl_source: declared
  description: The Users > Learning Paths API from Skilljar — 1 operation(s) for users > learning paths.
  name: Skilljar Users > Learning Paths API
  phrasing_intents:
  - id: users_published_path_enrollments_list
    intent: List a user's learning path enrollments
    question: Which learning paths has a user enrolled in?
  phrasing_ops: 1
  slug: skilljar-users-learning-paths-api
- baseURL: https://api.skilljar.com/v1/
  baseurl_source: declared
  description: The Users > Plans API from Skilljar — 1 operation(s) for users > plans.
  name: Skilljar Users > Plans API
  phrasing_intents:
  - id: users_plan_enrollments_list
    intent: List a user's plan enrollments
    question: Which plans is a user enrolled in?
  phrasing_ops: 1
  slug: skilljar-users-plans-api
- baseURL: https://api.skilljar.com/v1/
  baseurl_source: declared
  description: The Users > Published Courses API from Skilljar — 2 operation(s) for users > published courses.
  name: Skilljar Users > Published Courses API
  phrasing_intents:
  - id: users_published_courses_list
    intent: List a user's published course progress
    question: Which published courses has a user enrolled in, and what progress have they made?
  - id: users_published_courses_retrieve
    intent: Get one user's progress on a course
    question: What progress has a user made on one specific published course?
  - id: users_published_courses_update
    intent: Set a user's progress on a course
    question: How do I set a learner's progress on a published course?
  - id: users_published_courses_partial_update
    intent: Update a user's progress in a published course
    question: Can I mark just one course as complete for a learner?
  phrasing_ops: 4
  slug: skilljar-users-published-courses-api
- baseURL: https://api.skilljar.com/v1/
  baseurl_source: declared
  description: The Users > Published Courses > Lessons API from Skilljar — 2 operation(s) for users > published courses > lessons.
  name: Skilljar Users > Published Courses > Lessons API
  phrasing_intents:
  - id: users_published_courses_lessons_list
    intent: List a user's lesson progress in a course
    question: How far has a learner gotten through a published course?
  - id: users_published_courses_lessons_retrieve
    intent: Get one lesson's progress for a user
    question: Did a learner complete a specific lesson in a course?
  - id: users_published_courses_lessons_update
    intent: Mark a lesson complete for a user
    question: How do I mark a learner's lesson as complete?
  - id: users_published_courses_lessons_partial_update
    intent: Partially update a learner's lesson progress
    question: Can I partially update a user's progress on a lesson without resending the whole object?
  phrasing_ops: 4
  slug: skilljar-users-published-courses-lessons-api
- baseURL: https://api.skilljar.com/v1/
  baseurl_source: declared
  description: The VILT > Session Events API from Skilljar — 2 operation(s) for vilt > session events.
  name: Skilljar VILT > Session Events API
  phrasing_intents:
  - id: vilt_session_events_list
    intent: List VILT session events
    question: Which live virtual instructor-led training sessions happened in a course?
  - id: vilt_session_events_retrieve
    intent: Get a VILT session event
    question: What are the details of one live training session event?
  phrasing_ops: 2
  slug: skilljar-vilt-session-events-api
- baseURL: https://api.skilljar.com/v1/
  baseurl_source: declared
  description: The VILT > Session Registrations API from Skilljar — 2 operation(s) for vilt > session registrations.
  name: Skilljar VILT > Session Registrations API
  phrasing_intents:
  - id: vilt_session_registrations_list
    intent: List VILT session registrations
    question: Who is registered for a VILT session?
  - id: vilt_session_registrations_create
    intent: Register a user for a VILT session
    question: How do I sign a student up for a VILT session?
  - id: vilt_session_registrations_retrieve
    intent: Get a VILT session registration
    question: What are the details of one VILT session registration?
  - id: vilt_session_registrations_update
    intent: Mark a VILT session registration attended
    question: How do I record that a student attended a VILT session?
  - id: vilt_session_registrations_partial_update
    intent: Update a VILT session registration (PATCH)
    question: Can I change a VILT session registration with a PATCH request?
  - id: vilt_session_registrations_destroy
    intent: Delete a VILT session registration
    question: How do I remove a student's registration from a VILT session?
  phrasing_ops: 6
  slug: skilljar-vilt-session-registrations-api
- baseURL: https://api.skilljar.com/v1/
  baseurl_source: declared
  description: The Web Packages API from Skilljar — 3 operation(s) for web packages.
  name: Skilljar Web Packages API
  phrasing_intents:
  - id: web_packages_list
    intent: List hosted web packages
    question: Which hosted web packages does my organization have?
  - id: web_packages_create
    intent: Host a zip file as a web package
    question: How do I make a zip file available as a hosted web package?
  - id: web_packages_retrieve
    intent: Get a hosted web package
    question: Where do I get the download link for a hosted web package?
  - id: web_packages_destroy
    intent: Delete a hosted web package
    question: Can I delete a web package that lessons still point to?
  - id: web_packages_lessons_update
    intent: Update lesson associations of a web package
    question: How do I change which lessons a web package is associated with?
  phrasing_ops: 5
  slug: skilljar-web-packages-api
- baseURL: https://api.skilljar.com/v1/
  baseurl_source: declared
  description: The Webhooks API from Skilljar — 13 operation(s) for webhooks.
  name: Skilljar Webhooks API
  phrasing_intents:
  - id: webhooks_list
    intent: List webhooks
    question: Which webhooks are registered to receive Skilljar events?
  - id: webhooks_create
    intent: Create a webhook
    question: How do I get notified when a learner completes a course?
  - id: webhooks_retrieve
    intent: Get a webhook
    question: What URL and event type does a specific webhook use?
  - id: webhooks_update
    intent: Replace a webhook
    question: How do I change a webhook's URL in one full update?
  - id: webhooks_partial_update
    intent: Change some webhook fields
    question: Can I deactivate a webhook without resending its URL?
  - id: webhooks_destroy
    intent: Delete a webhook
    question: How do I stop a webhook from sending notifications?
  - id: webhooks_ping_create
    intent: Ping a webhook
    question: How do I test that my webhook endpoint is reachable?
  - id: webhooks_sample_course_completion_retrieve
    intent: Get a sample course completion event
    question: What does a course completion webhook event look like?
  phrasing_ops: 17
  slug: skilljar-webhooks-api
artifact_total: 167
asyncapis:
- description: ''
  name: Skilljar Webhooks
  slug: skilljar-webhooks
collections:
- collection_type: open
  name: Skilljar Assets API
  slug: open-skilljar-assets-api
- collection_type: open
  name: Skilljar Assets Courses API
  slug: open-skilljar-courses-api
- collection_type: open
  name: Skilljar Assets Courses > Labels API
  slug: open-skilljar-courses-labels-api
- collection_type: open
  name: Skilljar Assets Courses > Lessons API
  slug: open-skilljar-courses-lessons-api
- collection_type: open
  name: Skilljar Assets Domains > Access Codes > Codes API
  slug: open-skilljar-domains-access-codes-codes-api
- collection_type: open
  name: Skilljar Assets Domains > Access Codes > Pools API
  slug: open-skilljar-domains-access-codes-pools-api
- collection_type: open
  name: Skilljar Assets Domains API
  slug: open-skilljar-domains-api
- collection_type: open
  name: Skilljar Assets Domains > Catalog Page > Page Items (Classic) API
  slug: open-skilljar-domains-catalog-page-page-items-classic-api
- collection_type: open
  name: Skilljar Assets Domains > Catalog Pages API
  slug: open-skilljar-domains-catalog-pages-api
- collection_type: open
  name: Skilljar Assets Domains > Catalog Pages (Builder) > Component Content Block API
  slug: open-skilljar-domains-catalog-pages-builder-component-content-block-api
- collection_type: open
  name: Skilljar Assets Domains > Catalog Pages (Builder) > Content Blocks API
  slug: open-skilljar-domains-catalog-pages-builder-content-blocks-api
- collection_type: open
  name: Skilljar Assets Domains > Catalog Pages (Builder) > HTML Content Blocks API
  slug: open-skilljar-domains-catalog-pages-builder-html-content-blocks-api
- collection_type: open
  name: Skilljar Assets Domains > Catalog Pages (Builder) > Tile Containers API
  slug: open-skilljar-domains-catalog-pages-builder-tile-containers-api
- collection_type: open
  name: Skilljar Assets Domains > Catalog Pages (Builder) > Tile Containers > Tile Items API
  slug: open-skilljar-domains-catalog-pages-builder-tile-containers-tile-items-api
- collection_type: open
  name: Skilljar Assets Domains > Catalog Pages > Tags API
  slug: open-skilljar-domains-catalog-pages-tags-api
- collection_type: open
  name: Skilljar Assets Domains > Course Series API
  slug: open-skilljar-domains-course-series-api
- collection_type: open
  name: Skilljar Assets Domains > Course Series > Published Courses API
  slug: open-skilljar-domains-course-series-published-courses-api
- collection_type: open
  name: Skilljar Assets Domains > Manager Access API
  slug: open-skilljar-domains-manager-access-api
- collection_type: open
  name: Skilljar Assets Domains > Plans API
  slug: open-skilljar-domains-plans-api
- collection_type: open
  name: Skilljar Assets Domains > Plans > Enrollments API
  slug: open-skilljar-domains-plans-enrollments-api
- collection_type: open
  name: Skilljar Assets Domains > Published Courses API
  slug: open-skilljar-domains-published-courses-api
- collection_type: open
  name: Skilljar Assets Domains > Published Courses > Enrollments API
  slug: open-skilljar-domains-published-courses-enrollments-api
- collection_type: open
  name: Skilljar Assets Domains > Published Courses > Prerequisites API
  slug: open-skilljar-domains-published-courses-prerequisites-api
- collection_type: open
  name: Skilljar Assets Domains > Published Courses > Reenrollment Rule API
  slug: open-skilljar-domains-published-courses-reenrollment-rule-api
- collection_type: open
  name: Skilljar Assets Domains > Published Courses > Student Group Prerequisites API
  slug: open-skilljar-domains-published-courses-student-group-prerequisites-api
- collection_type: open
  name: Skilljar Assets Domains > Published Courses > Tags API
  slug: open-skilljar-domains-published-courses-tags-api
- collection_type: open
  name: Skilljar Assets Domains > Published Courses > Visibility Overrides API
  slug: open-skilljar-domains-published-courses-visibility-overrides-api
- collection_type: open
  name: Skilljar Assets Domains > Published Paths API
  slug: open-skilljar-domains-published-paths-api
- collection_type: open
  name: Skilljar Assets Domains > Published Paths > Enrollments API
  slug: open-skilljar-domains-published-paths-enrollments-api
- collection_type: open
  name: Skilljar Assets Domains > Published Paths > Labels API
  slug: open-skilljar-domains-published-paths-labels-api
- collection_type: open
  name: Skilljar Assets Domains > Published Paths > Path Items API
  slug: open-skilljar-domains-published-paths-path-items-api
- collection_type: open
  name: Skilljar Assets Domains > Published Paths > Tags API
  slug: open-skilljar-domains-published-paths-tags-api
- collection_type: open
  name: Skilljar Assets Domains > Published Paths > Visibility Overrides API
  slug: open-skilljar-domains-published-paths-visibility-overrides-api
- collection_type: open
  name: Skilljar Assets Domains > Signup Fields API
  slug: open-skilljar-domains-signup-fields-api
- collection_type: open
  name: Skilljar Assets Domains > Users API
  slug: open-skilljar-domains-users-api
- collection_type: open
  name: Skilljar Assets Domains > Users > Invites API
  slug: open-skilljar-domains-users-invites-api
- collection_type: open
  name: Skilljar Assets Domains > Users > Signup Fields API
  slug: open-skilljar-domains-users-signup-fields-api
- collection_type: open
  name: Skilljar Assets Group Categories API
  slug: open-skilljar-group-categories-api
- collection_type: open
  name: Skilljar Assets Groups > Access Code Pools API
  slug: open-skilljar-groups-access-code-pools-api
- collection_type: open
  name: Skilljar Assets Groups API
  slug: open-skilljar-groups-api
- collection_type: open
  name: Skilljar Assets Groups > Email Domain Rules API
  slug: open-skilljar-groups-email-domain-rules-api
- collection_type: open
  name: Skilljar Assets Groups > Users API
  slug: open-skilljar-groups-users-api
- collection_type: open
  name: Skilljar Assets Instructor Led Events > Sessions API
  slug: open-skilljar-instructor-led-events-sessions-api
- collection_type: open
  name: Skilljar Assets Instructor Led Training > Instructors API
  slug: open-skilljar-instructor-led-training-instructors-api
- collection_type: open
  name: Skilljar Assets Instructor Led Training > Multi-Session Events API
  slug: open-skilljar-instructor-led-training-multi-session-events-api
- collection_type: open
  name: Skilljar Assets Labels API
  slug: open-skilljar-labels-api
- collection_type: open
  name: Skilljar Assets Lesson Progress API
  slug: open-skilljar-lesson-progress-api
- collection_type: open
  name: Skilljar Assets Lessons > Lesson Content Items API
  slug: open-skilljar-lessons-lesson-content-items-api
- collection_type: open
  name: Skilljar Assets Lessons > Rating Content Blocks API
  slug: open-skilljar-lessons-rating-content-blocks-api
- collection_type: open
  name: Skilljar Assets License Package Seats API
  slug: open-skilljar-license-package-seats-api
- collection_type: open
  name: Skilljar Assets License Packages API
  slug: open-skilljar-license-packages-api
- collection_type: open
  name: Skilljar Assets Offers API
  slug: open-skilljar-offers-api
- collection_type: open
  name: Skilljar Assets Paths API
  slug: open-skilljar-paths-api
- collection_type: open
  name: Skilljar Assets Paths > Path Items API
  slug: open-skilljar-paths-path-items-api
- collection_type: open
  name: Skilljar Assets Ping API
  slug: open-skilljar-ping-api
- collection_type: open
  name: Skilljar Assets Progress Tokens API
  slug: open-skilljar-progress-tokens-api
- collection_type: open
  name: Skilljar Assets Promo Codes > Codes API
  slug: open-skilljar-promo-codes-codes-api
- collection_type: open
  name: Skilljar Assets Promo Codes > Pools API
  slug: open-skilljar-promo-codes-pools-api
- collection_type: open
  name: Skilljar Assets Promo Codes > Promo Code Pools > Offers API
  slug: open-skilljar-promo-codes-promo-code-pools-offers-api
- collection_type: open
  name: Skilljar Assets Purchases API
  slug: open-skilljar-purchases-api
- collection_type: open
  name: Skilljar Assets Question Banks API
  slug: open-skilljar-question-banks-api
- collection_type: open
  name: Skilljar Assets Question Banks > Questions API
  slug: open-skilljar-question-banks-questions-api
- collection_type: open
  name: Skilljar Assets Quiz Questions API
  slug: open-skilljar-quiz-questions-api
- collection_type: open
  name: Skilljar Assets Quizzes API
  slug: open-skilljar-quizzes-api
- collection_type: open
  name: Skilljar Assets Quizzes > Question Banks API
  slug: open-skilljar-quizzes-question-banks-api
- collection_type: open
  name: Skilljar Assets Quizzes > Questions API
  slug: open-skilljar-quizzes-questions-api
- collection_type: open
  name: Skilljar Assets tags API
  slug: open-skilljar-tags-api
- collection_type: open
  name: Skilljar Assets Training Credit Codes API
  slug: open-skilljar-training-credit-codes-api
- collection_type: open
  name: Skilljar Assets Users API
  slug: open-skilljar-users-api
- collection_type: open
  name: Skilljar Assets Users > Groups API
  slug: open-skilljar-users-groups-api
- collection_type: open
  name: Skilljar Assets Users > Learning Paths API
  slug: open-skilljar-users-learning-paths-api
- collection_type: open
  name: Skilljar Assets Users > Plans API
  slug: open-skilljar-users-plans-api
- collection_type: open
  name: Skilljar Assets Users > Published Courses API
  slug: open-skilljar-users-published-courses-api
- collection_type: open
  name: Skilljar Assets Users > Published Courses > Lessons API
  slug: open-skilljar-users-published-courses-lessons-api
- collection_type: open
  name: Skilljar Assets VILT > Session Events API
  slug: open-skilljar-vilt-session-events-api
- collection_type: open
  name: Skilljar Assets VILT > Session Registrations API
  slug: open-skilljar-vilt-session-registrations-api
- collection_type: open
  name: Skilljar Assets Web Packages API
  slug: open-skilljar-web-packages-api
- collection_type: open
  name: Skilljar Assets Webhooks API
  slug: open-skilljar-webhooks-api
common:
- group: commercial
  href: https://artifacts.apis.io/skilljar/plans/skilljar-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/skilljar-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/skilljar/capabilities/skilljar-capability-edges.yml
  title: Skilljar Business Capability Map
  type: CapabilityMap
  url: capabilities/skilljar-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/skilljar/overlays/skilljar-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/skilljar-openapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.skilljar.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.skilljar.com/
- group: docs
  title: ''
  type: Documentation
  url: https://support.gainsight.com/Skilljar/Develop_and_Customize/API/Getting_started_with_the_Skilljar_API
- group: docs
  title: ''
  type: APIReference
  url: https://api.skilljar.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://support.gainsight.com/Skilljar/Develop_and_Customize/API/Getting_started_with_the_Skilljar_API
- group: operate
  title: ''
  type: Support
  url: https://support.gainsight.com/Skilljar
- group: company
  title: ''
  type: Blog
  url: https://www.skilljar.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/skilljar
- group: commercial
  title: ''
  type: Pricing
  url: https://www.skilljar.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.skilljar.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.skilljar.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.skilljar.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.skilljar.com/
- group: auth
  href: https://artifacts.apis.io/skilljar/authentication/skilljar-authentication.yml
  title: ''
  type: Authentication
  url: authentication/skilljar-authentication.yml
- group: auth
  href: https://artifacts.apis.io/skilljar/scopes/skilljar-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/skilljar-scopes.yml
- group: design
  href: https://artifacts.apis.io/skilljar/conventions/skilljar-conventions.yml
  title: ''
  type: Conventions
  url: conventions/skilljar-conventions.yml
- group: design
  href: https://artifacts.apis.io/skilljar/conventions/skilljar-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/skilljar-conventions.yml
- group: design
  href: https://artifacts.apis.io/skilljar/errors/skilljar-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/skilljar-problem-types.yml
- group: design
  href: https://artifacts.apis.io/skilljar/lifecycle/skilljar-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/skilljar-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/skilljar/well-known/skilljar-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/skilljar-well-known.yml
- group: design
  href: https://artifacts.apis.io/skilljar/conformance/skilljar-conformance.yml
  title: ''
  type: Conformance
  url: conformance/skilljar-conformance.yml
- group: auth
  href: https://artifacts.apis.io/skilljar/security/skilljar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skilljar-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/skilljar/agentic-access/skilljar-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/skilljar-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/skilljar/mcp/skilljar-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/skilljar-mcp.yml
- group: agent
  href: https://artifacts.apis.io/skilljar/llms/skilljar-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/skilljar-llms.txt
- group: design
  href: https://artifacts.apis.io/skilljar/data-model/skilljar-data-model.yml
  title: ''
  type: DataModel
  url: data-model/skilljar-data-model.yml
- group: design
  href: https://artifacts.apis.io/skilljar/asyncapi/skilljar-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/skilljar-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/skilljar/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/skilljar/terms/skilljar-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/skilljar-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/skilljar/privacy/skilljar-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/skilljar-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/skilljar/eligibility/skilljar-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/skilljar-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/skilljar/ai-preferences/skilljar-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/skilljar-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/skilljar/data-license/skilljar-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/skilljar-data-license.yml
created: '2026-07-17'
description: 'Skilljar is a customer education and external learning management (LMS) platform, now part of Gainsight, used to build, publish, and measure training academies, courses, learning paths, and certification programs for customers and partners. Its REST API provides comprehensive programmatic access to the platform: courses and lessons, published courses and catalog pages, learning paths, training domains, users and groups, enrollments and progress, quizzes and question banks, purchases and promo codes, instructor-led and virtual (VILT) training, and real-time webhooks. The published OpenAPI 3.0.3 definition covers 160 paths and 340 operations across 420 schemas, with an HTTP Basic API-key v1 surface and a newer v2 OAuth 2.0 surface (PKCE, ~89 scopes).'
finops:
- has_sources: true
  method: derived
  name: Skilljar Finops
  primary_unit: add-on
  service_category: ''
  slug: skilljar-finops
  template: false
image: https://cdn.prod.website-files.com/65f2e85a59750ccb710adbf3/65f97abc87919ff34fc3f4ea_Favicon.svg
layout: provider
modified: '2026-07-21'
name: Skilljar
nav: Providers
network: true
overview: 'Skilljar publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 78 APIs, including Assets API, Courses API, Courses > Labels API, and 75 more. Tagged areas include Company, Education, LMS, Customer Education, and Training.


  The Skilljar catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Skilljar''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 29 more developer resources.'
plans:
- name: Skilljar Plans Pricing
  plan_count: 6
  slug: skilljar-plans-pricing
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Skilljar API Rules
  rule_count: 50
  severity_counts:
    error: 34
    hint: 0
    info: 2
    warn: 14
  slug: skilljar-rules
scopes:
- name: Skilljar Scopes
  scope_count: 89
  slug: skilljar-scopes
  summary_line: 89 scopes · authorizationCode
score:
  band: strong
  composite: 58.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.77
      facet: regulatory
      mean: 18.4
      score: 30.2
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 55.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.98
  coverage:
    artifact_dirs: 38
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 59.1
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 58.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 78
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/skilljar/skilljar-2026-08-17T081918.png
security:
- kind: authentication
  name: Skilljar Authentication
  slug: skilljar-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: Skilljar Domain Security
  slug: skilljar-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Enroll a user in a published course
  slug: skilljar-enroll-user-in-course
  url: https://artifacts.apis.io/skilljar/skills/skilljar-enroll-user-in-course.md
- name: Report a learner's course progress
  slug: skilljar-report-learner-progress
  url: https://artifacts.apis.io/skilljar/skills/skilljar-report-learner-progress.md
- name: Subscribe to Skilljar platform events with webhooks
  slug: skilljar-subscribe-to-webhooks
  url: https://artifacts.apis.io/skilljar/skills/skilljar-subscribe-to-webhooks.md
slug: skilljar
tags:
- Company
- Education
- LMS
- Customer Education
- Training
- Online Courses
- Certification
- Webhook
- Enrollment
website: https://www.skilljar.com/
---
